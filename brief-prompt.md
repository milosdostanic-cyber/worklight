# How to build the brief

Make today's brief for the user in `~/.worklight/config.json`. It says what to work on today, in order, and why. Every item must come from a source you read today.

## 1. Time window

- Take today's date and weekday from the system clock, in the user's time zone.
- New input: everything since the start of the last working day.
- Open items: anything still open from the last 14 days.

## 2. Read the sources

Read only what `sources` in the config names, plus the calendar. Do not write, comment, move or send anything. Read every source again on each build. Do not reuse conclusions from an earlier build.

| Source | What to take |
|---|---|
| Google Calendar | Today's meetings, who has not replied, and who is away in the next 10 days. |
| Jira | The user's open issues in `jiraProjects`, issues that mention them, and new comments on their work. |
| Confluence | Recently changed pages in `confluenceSpaces` that mention the user or their role. |
| Team chat | Only `chatChannels`. Slack through its connector. Discord through Claude in Chrome, see below. |
| Meeting notes | `meetingNotes` (Granola, or notes documents in Google Drive). Summaries can give a task to the wrong person, so check a surprising item twice. |
| Figma | `figmaFiles`: open comments from other people, and frames marked Ready for Dev. |
| GitHub | The repositories in `repos`: reviews requested from the user, their open pull requests, failing checks. |
| PostHog | Only if `analytics` is set: errors and rage clicks in the last 7 days, at most 3 calls. |
| Notes file | If `notesFile` is set, read its newest entries. |

**Discord.** Open a new Chrome tab. Open each link in `chatChannels`, read the messages in the time window, then close the tab. Open no other channel or direct message. Never write, react or join a call. If a sign-in page or a CAPTCHA shows, stop: never type a password. Ask the user to sign in, or mark Discord as failed when nobody can answer.

A source that fails goes into `sources` with `ok: false` and a short `note`.

Read the page's `done` collection first. Do not list a finished task again. Keep the same `id` for a task you carry over.

## Projects

The user's projects are `projects` in the config, with names in `projectNames`. With two or more:

- Write `projects` in `data.json`: `[{ "key": "APP", "name": "Booking app" }]`.
- Give every item in `top`, `week`, `waiting`, `decisions`, `checks`, `later` and `strategy.items` a `project` key. Take it from the ticket key, else from `sourceProjects` or `repos[].project`. Leave it out when it belongs to all projects or you cannot tell.
- The order and the limit of 4 cards in `top` are across all projects together.
- In the standup text, name the project for each thing.

## 3. Order the work

Never give a task or a step that asks the user to change something their role cannot change, see `SKILL.md`, **Who can change what**. Turn it into a step to ask the person who can.

1. Someone is blocked by the user, or by a choice they must make today.
2. There is a hard deadline, or the person they need leaves soon.
3. A lead or a teammate asked for it with a date.
4. The user planned it themselves.
5. Everything else goes to This week, Waiting on others, or Coming later.

The first card in `top` is the main task of the day. The page gives it the "Main task" tag, so put the most urgent open task first.

At most 4 open cards in `top`. `top` holds only work that is assigned to the user or that someone asked them for by name. Work that only might be theirs goes to `week`, and its first step is to ask the owner.

## 4. What by role

- `designer`: tickets with an open design choice, design review and QA, comments in Figma.
- `pm`: decisions that wait, scope changes, items with no owner, what stakeholders asked for.
- `developer`: reviews requested, blocked tickets, failing checks, bugs assigned to them.
- `lead`: blocked people, work at risk, open decisions, who is away.

## 5. Write `~/.worklight/data.json`

Use `sample/data.json` as the shape. Required:

- `dateLabel`, `dateShort`, `iso`, `summary`
- `meetings`: `{ time, end, title, note?, noReply? }`
- `top` and `week`: `{ id, title, why or detail, when, people, tag, deliverable: { type, what }, basis: { type, source, note, ref }, next: [{ tool, text, url }], confirm?: { kind, title, text }, context?, explain: { what, why, do }, sources?: [{ label, url }], visuals? }`
  - `id`: small letters, numbers and hyphens, unique for the day.
  - `tag`: "Blocks dev", "Deadline", "Check", "Your plan", "To do" or "Ask first".
  - `basis.type`: "assigned" or "mentioned".
  - `tool`: figma, jira, confluence, github, slack, discord, calendar, report or meeting.
  - `week` cards always need `when`.
- `waiting`: `{ who, what, since }`
- `away`: `{ who, when }`
- `decisions`, `checks`, `later`: `{ id, title, what, you, more, when, who?, link? }`. `title` makes sense alone. `you` says what it means for the user.
- `sources`: `{ name, ok, note? }`
- `strategy`: `{ title, intro, items }`. Each item: `{ id, layers, title, insight, why, propose, callout: { title, text }, steps, evidence: [{ label, url }], explain }`. Give 0 to 3 ideas, only strong ones, and check every fact twice. For designers, `layers` uses the Layers of Product Design: Observed behaviour, Domain, User needs, Product strategy, Conceptual model, Interaction flow, Surface. For other roles, leave `layers` as an empty list.
- `daily`: `{ meeting, text, explain }`

All links must start with `https://`.

Screens: a card about a screen can have `visuals`: `{ label, img, proto?, figma?, ready? }`. Save pictures as `~/.worklight/out/img/<iso>/<id>-<n>.jpg`, at most 760 px wide. Never type a password to get a picture. Skip pictures when you cannot take them.

## 6. Standup text

- Write it as the user speaking to the team, in first person.
- It sounds like natural talk with a colleague, never a labelled list.
- 4 to 6 short sentences. Two sentences in a paragraph, a blank line between paragraphs.
- Say what is in progress, what is blocked and what comes next. Name a person only when you need an answer from them.

## 7. Writing rules

- Plain English. 8 to 15 words per sentence, never more than 20.
- Say who does what. Use "you" for the user.
- Keep ticket keys, names, numbers and dates exactly as the sources write them.
- `explain` is for someone who knows nothing about the project. `why` is the longest part: 3 to 6 sentences.
- If two sources disagree, put both in `checks` and pick neither.
- Do not add your own ideas as tasks. Ideas go only to `strategy`.

## 8. New proposals

Read the `proposals` collection before you write `strategy`. Do not propose again what is accepted, declined or in progress. For each new one, write `proposals/<id>`: `{ id, title, layers, date, status: "proposed", by: "check", at }`. Never change a status with `by: "you"`.
