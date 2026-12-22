"""Build the Worklight page from your config and today's data.

    python3 -I build.py                      uses ~/.worklight/config.json and data.json
    python3 -I build.py --data sample/data.json --config config.example.json --home /tmp/demo

The page is written to <home>/out/worklight.html. Images named in data.json as
"img/<date>/<name>.jpg" are read from <home>/out/ and put inside the page.
Only the standard library is used.
"""
import argparse, base64, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE_KEYS = ('people', 'projects', 'ticketBase', 'standupName', 'desktopButtons', 'workDir', 'homeDir', 'claudePath')


def stop(message):
    print(message)
    sys.exit(1)


def load(path, hint):
    if not os.path.exists(path):
        stop(f'Missing {path}. {hint}')
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except ValueError as err:
        stop(f'{path} is not valid JSON: {err}')


def check(data):
    """Return the problems that would break the page or leave a card half empty."""
    bad = []

    def need(item, keys, label):
        for key in keys:
            if not isinstance(item, dict) or item.get(key) in (None, ''):
                bad.append(f'{label} has no "{key}"')

    need(data, ['dateLabel', 'iso', 'daily'], 'data')
    for key in ('top', 'week', 'decisions', 'checks'):
        if not isinstance(data.get(key), list):
            bad.append(f'data has no list "{key}"')
    if bad:
        return bad
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(data['iso'])):
        bad.append('"iso" must look like 2026-01-15')

    seen = set()

    def card_id(item):
        cid = str(item.get('id', ''))
        if not re.fullmatch(r'[a-z0-9-]{1,60}', cid):
            bad.append(f'id "{cid}" must use only small letters, numbers and hyphens')
        elif cid in seen:
            bad.append(f'id "{cid}" is used twice')
        seen.add(cid)

    for group in ('top', 'week'):
        for card in data[group]:
            label = card.get('id') or card.get('title') or group
            need(card, ['id', 'title', 'people', 'deliverable', 'basis', 'next', 'explain'], label)
            need(card.get('explain') or {}, ['what', 'why', 'do'], f'{label} explain')
            if group == 'week':
                need(card, ['when'], label)
            card_id(card)
    for item in (data.get('strategy') or {}).get('items', []):
        label = item.get('id') or item.get('title') or 'proposal'
        need(item, ['id', 'title', 'steps', 'evidence'], label)
        if not isinstance(item.get('layers'), list):
            bad.append(f'{label} needs a list "layers" (it can be empty)')
        card_id(item)
    for group in ('decisions', 'checks', 'later'):
        for item in data.get(group, []):
            need(item, ['id', 'title', 'what', 'you', 'more', 'when'], f'{group} {item.get("id") or item.get("title")}')
    known = {p.get('key') for p in data.get('projects', []) if isinstance(p, dict)}
    tagged = [c for g in ('top', 'week', 'waiting', 'decisions', 'checks', 'later') for c in data.get(g, [])]
    for item in tagged + (data.get('strategy') or {}).get('items', []):
        if item.get('project') and item['project'] not in known:
            bad.append(f'project "{item["project"]}" is not in the list "projects"')
    text = (data.get('daily') or {}).get('text', '')
    if '\n\n' not in text:
        bad.append('daily.text needs a blank line between paragraphs')
    return bad


def as_js(value):
    # "<" is escaped so that text from a ticket or a chat can never close the script tag.
    return json.dumps(value, ensure_ascii=False).replace('<', '\\u003c').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')


def main():
    args = argparse.ArgumentParser()
    args.add_argument('--home', default=os.environ.get('WORKLIGHT_HOME', '~/.worklight'))
    args.add_argument('--data')
    args.add_argument('--config')
    a = args.parse_args()
    home = os.path.abspath(os.path.expanduser(a.home))
    config = load(a.config or os.path.join(home, 'config.json'), 'Run /worklight setup first.')
    data = load(a.data or os.path.join(home, 'data.json'), 'Run /worklight to collect today\'s data.')

    problems = check(data)
    if problems:
        stop('data.json needs work:\n' + '\n'.join(problems))

    out = os.path.join(home, 'out')
    os.makedirs(out, exist_ok=True)

    images, missing = {}, []
    for path in sorted(set(re.findall(r'"(img/[^"]+\.(?:jpg|jpeg|png))"', json.dumps(data, ensure_ascii=False)))):
        full = os.path.realpath(os.path.join(out, path))
        if not full.startswith(os.path.realpath(out) + os.sep) or not os.path.isfile(full):
            missing.append(path)
            continue
        mime = 'image/png' if path.endswith('.png') else 'image/jpeg'
        with open(full, 'rb') as f:
            images[path] = f'data:{mime};base64,' + base64.b64encode(f.read()).decode()

    with open(os.path.join(HERE, 'template.html'), encoding='utf-8') as f:
        page = f.read()
    if not config.get('desktopButtons'):
        page = re.sub(r'<script type="application/json" id="claude-artifacts-manifest">.*?</script>\n?', '', page, flags=re.S)
    parts = {
        '/*CONFIG*/': 'const CFG = ' + as_js({k: config[k] for k in PAGE_KEYS if k in config}) + ';',
        '/*DATA*/': 'const BRIEF = ' + as_js(data) + ';',
        '/*IMAGES*/': 'const IMAGES = ' + as_js(images) + ';',
    }
    # One pass, so text inside the data is never treated as another placeholder.
    page = re.sub('|'.join(re.escape(k) for k in parts), lambda m: parts[m.group(0)], page)

    target = os.path.join(out, 'worklight.html')
    with open(target, 'w', encoding='utf-8') as f:
        f.write(page)
    with open(os.path.join(out, f'data-{data["iso"]}.json'), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(f'Built {target}, {len(images)} images, {len(page) // 1024} KB')
    if missing:
        stop('Missing images: ' + ', '.join(missing))


if __name__ == '__main__':
    main()
