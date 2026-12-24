# Worklight

Worklight is a Claude Code skill. It reads your work tools and builds one private page for your day.

The page shows:

- **Today and This week:** your tasks in order, with the reason, next steps and links. The first task of the day has a **Main task** tag.
- **Strategy:** up to three ideas you can suggest to the team.
- **Context:** what was decided, what to check, what comes later and who is away.
- **Daily:** a short text you can say at the standup.

Each task has a **Work on this ticket** button and a **Check if done** button.

## Quick start

1. Check that you have what is listed in [Before you start](#before-you-start).
2. Clone the repository into your Claude Code skills folder:

   ```bash
   git clone https://github.com/milosdostanic-cyber/worklight.git ~/.claude/skills/worklight
   ```

3. Start `claude` and type `/worklight`.

The first time, Worklight sets itself up with you. After that, `/worklight` goes straight to your brief.

To only look around first, type `/worklight demo`. It shows the page with made-up data and needs no tools.

## First run

Worklight does this once:

1. Checks that Claude Code, Python 3 and Git are there.
2. Checks which tools are already connected.
3. Confirms your company account, then asks your name, role and which tools your team uses.
4. Connects only the missing tools, after you agree. Then it opens each sign-in in your browser.
5. Shows your Jira projects and Confluence spaces, and you pick the ones you work on. With two or more, the page gets a project filter and every card shows its project.
6. Asks what to read: Jira projects, channels, Figma files and so on, and which repositories you work on.
7. Tests the required tools and offers to build your first brief.

Some steps stay yours: signing in, adding the Google connectors, the GitHub token and the Chrome extension. If a new tool does not load right away, Worklight asks you to restart Claude Code. Your answers are saved.

To change something later, run `/worklight setup`.

The first build can take a while, because Claude reads every source. Claude asks before it uses a tool for the first time.

## Company accounts

Worklight connects every tool with your work account, not your private one. It checks which account each tool is signed in to. If it finds a private account, it does not read from it and offers to switch. It uses a private account only when you clearly ask for it, for that one tool.

## What each role can change

| | Figma files | Code repositories |
|---|---|---|
| Designer | Yes | Only those marked for designers, for example a prototype |
| Developer | No, read only | Those marked for developers |
| PM and team lead | No, read only | No, read only |

Claude follows these rules as instructions. They are not a technical lock. Real access is still set in Figma and GitHub.

## Before you start

You need:

- **Claude Code**, a recent version. Run `claude update` to get it.
- **A claude.ai account on a Pro, Max, Team or Enterprise plan.** Sign in with `/login`. An API key, Amazon Bedrock or Google Cloud cannot publish the page. Your company can also turn artifacts off.
- **Python 3** and **Git**.

## Connect your tools (required)

**Worklight does not build a brief until the required tools for your role are connected.** It checks them before every build and tells you which one is missing.

[The first run](#first-run) connects them with you. Use the steps below only if you want to do it yourself, or for the steps that stay yours.

| Your role | Required | Recommended |
|---|---|---|
| Product designer | Google Calendar, Atlassian (Jira and Confluence), Figma | Slack or Discord, Granola, Google Drive, PostHog |
| Product manager | Google Calendar, Atlassian, meeting notes (Granola or Google Drive) | Slack or Discord, PostHog, Figma |
| Developer or QA | Google Calendar, Atlassian, GitHub | Slack or Discord, Figma, meeting notes |
| Team lead or engineering manager | Google Calendar, Atlassian, GitHub, team chat (Slack or Discord) | Meeting notes, Google Drive, PostHog |

Worklight expects Jira. It has not been tried with another task tracker.

### How to connect each tool by hand

Run the commands in your terminal, not inside a Claude Code session. `--scope user` makes the tool work in every project.

**Google Calendar and Google Drive**

Add them as connectors at <https://claude.ai/customize/connectors>. They then appear in Claude Code, if you signed in with the same claude.ai account. On Team and Enterprise, an owner may need to allow them first.

**Atlassian (Jira and Confluence)**

```bash
claude mcp add --transport http --scope user atlassian https://mcp.atlassian.com/v2/mcp
```

**Figma**

```bash
claude plugin install figma@claude-plugins-official
```

**GitHub**

Create a personal access token on GitHub. Give it only the access you need. Then run this with your token:

```bash
claude mcp add-json --scope user github '{"type":"http","url":"https://api.githubcopilot.com/mcp","headers":{"Authorization":"Bearer YOUR_GITHUB_TOKEN"}}'
```

Claude Code saves the token in its settings file on your computer. Never put it in this repository.

**Slack**

```bash
claude plugin install slack@claude-plugins-official
```

Your Slack admin may need to approve it.

**Granola**

```bash
claude mcp add --transport http --scope user granola https://mcp.granola.ai/mcp
```

**PostHog**

```bash
claude mcp add --transport http --scope user posthog https://mcp.posthog.com/mcp
```

**Discord**

Discord does not use an MCP server here. Worklight reads it in your own Chrome browser. Follow [Set up Discord](#set-up-discord).

### Sign in and check

1. Start `claude`.
2. Type `/mcp`.
3. Choose each tool that needs sign-in and finish it in the browser.
4. Check that every required tool shows as connected.

## Set up Discord

Claude opens Discord in your Chrome, in a new tab, and reads the channels you chose. It uses the Discord account that is signed in there. You do not need a bot, a token or an MCP server.

### Do this once

1. Install Google Chrome. Microsoft Edge and other Chromium browsers also work.
2. Install the **Claude in Chrome** extension from the Chrome Web Store. You need version 1.0.36 or later.
3. Sign in to the extension with the same claude.ai account and organization you use in Claude Code.
4. Open <https://discord.com/app> in that browser and sign in. The Discord desktop app is not enough, because Claude cannot read it.
5. Start Claude Code with Chrome turned on:

   ```bash
   claude --chrome
   ```

6. Type `/chrome` and check that the extension is connected. Here you can also turn Chrome on by default. Do that if you use the desktop buttons or a morning schedule.
7. Run `/worklight setup` and choose Discord as your team chat. Paste the link of each channel and direct message you want Claude to read. To get a link, open the channel in the browser and copy the address. It looks like `https://discord.com/channels/123/456`.
8. When Claude asks to use discord.com, allow it.

### Check this before every brief

- Chrome is open.
- The Claude in Chrome extension is turned on and signed in.
- You are still signed in to Discord in that browser.
- Claude Code runs with Chrome turned on.

### Good to know

- Claude reads only the channels and direct messages you listed. It never sends a message.
- When Claude opens a channel, Discord can mark its messages as read.
- If Discord shows a sign-in page or a CAPTCHA, Claude stops there. Sign in yourself and run `/worklight` again.
- Claude in Chrome does not work with an API key, Amazon Bedrock, Google Cloud or WSL.
- Check that your company and Discord's terms allow this before you use it at work.

### If Claude cannot reach Discord

1. Open `chrome://extensions` and check that the extension is installed and turned on.
2. Type `/chrome` in Claude Code and choose **Reconnect extension**.
3. Restart Chrome and Claude Code. The first setup often needs this.

## Daily use

| Command | What it does |
|---|---|
| `/worklight` | Builds today's brief and updates your page |
| `/worklight list` | Shows today's task ids |
| `/worklight start <id>` | Reads the sources for one task, asks you a few questions, then does the work |
| `/worklight check <id>` | Checks your tools to see if the task is done |
| `/worklight done <id>` | Reports finished work, so that one card updates on the open page |
| `/worklight setup` | Changes your role, tools or sources |
| `/worklight demo` | Shows the page with made-up data |

On the page, the buttons copy these commands. Paste them into Claude Code.

### Build it every morning

In the Claude desktop app, ask: "Run /worklight every working day at 9:00." The app must be open and the computer awake at that time.

### Desktop buttons (macOS only)

If you turn this on in `setup`, you can install the page as an app from the Claude desktop app. The buttons then work directly:

- **Work on this ticket** opens Terminal with Claude Code.
- **Check if done** and **Refresh** run Claude Code in the background.

This gives the page permission to run commands on your Mac. Leave it off if you are not sure. Your organization can block it.

## Your data and safety

- Your settings, data and pictures stay in `~/.worklight`. They are not part of this repository.
- The page is a private artifact in your own claude.ai account. It holds your brief, so think before you share it.
- Worklight only reads your tools. It writes the page and its own notes about finished tasks.
- It reads only the channels, files and repositories you name in `setup`.
- What Claude can change depends on your role, see [What each role can change](#what-each-role-can-change).

## What has been tested

- The page was built from the sample data and checked in Chrome.
- The product designer flow is the one the author uses, with their own version of this skill.
- The other roles use the same page, but nobody has tried them yet.
- The first run has not been tried by a new user or on a second computer yet.

## Problems

| Problem | What to do |
|---|---|
| "Claude can't publish" or you get a file without a link | Run `/status` and check that you use a claude.ai sign-in. Then run `/login`. |
| A claude.ai connector is missing in `/mcp` | Check `/status`. With an API key set, connectors do not load. |
| `data.json needs work` | Ask Claude to fix the listed fields and build again. |
| Ticks do not show on another device | The page could not use its database. Ticks stay in that browser. |
| The desktop buttons only copy | Install the page as an app, or your organization does not allow it. |

## License

[MIT](LICENSE)
