# Onboarding

Onboarding takes a new user from a fresh install to a first brief. It is what **Setup** does. It also runs by itself before any mode except **Demo**, while `~/.worklight/config.json` is missing or has `"setupDone": false`.

It runs once. After `"setupDone": true`, never start it again by itself and never ask its questions again: go straight to the mode the user asked for. A config without `setupDone` counts as done. The user can run `/worklight setup` at any time to change something. If a required tool later stops working, fix only that tool, with steps 4 to 6.

Do the steps in order. Say in one line what each step is for. Skip what is already in place, so a second run only fixes what is missing.

## 1. Check the computer

Run `claude --version`, `python3 --version` and `git --version`. If one is missing, say how to get it and stop.

## Company accounts only

Every connection uses the user's account at their company, whatever company that is. This covers Claude itself and every tool. A personal account is allowed only when the user clearly asks for it, for that one tool. "It is already signed in" is not a request.

- Run `claude auth status`. Show the `email` and `orgName`. Ask: is this your company account, and what is your company's email domain? If Claude is on a personal account, ask the user to run `claude auth login` with the company account, because connectors and the page belong to that account. Go on with a personal one only if they clearly choose it.
- After a tool is ready, make one read call that shows who is signed in: a user info, profile or account call, or the primary calendar. Compare it with the company domain or organization. Check tools that were already connected too.
- If it is a personal or another account, do not read anything else from it. Show the account and ask: connect the company account instead (recommended), or keep this one.
- To switch, run `claude mcp logout <name>` after the user agrees, then sign in again as in step 5. For a claude.ai connector, the user reconnects it at <https://claude.ai/customize/connectors>. Tell the user to pick the company account in the browser, which may offer a personal one first.
- If the account cannot be seen, ask the user which account it is.
- Discord accounts are often personal. Ask which account the user uses for work.

Save `"companyDomain"` in the config. List in `"personalTools"` only the tools the user asked to keep personal.

## 2. Check what is already connected

Do this first, before you ask anything. A tool can already be connected under another name, so check in this order:

1. The tools this session has. A claude.ai connector or a plugin counts.
2. `claude mcp list` and `claude plugin list`.

Look only for the tools in the table in step 4. Do not list the user's other servers. Never add a second copy of a tool that is already there.

## 3. Ask about the user

Ask with multiple-choice questions, up to 4 per call: name, role, the standup name, the team chat (Slack, Discord or none), meeting notes (Granola, Google Drive or none), and analytics (PostHog or none). When step 2 found a tool, offer it first.

Save the answers to `~/.worklight/config.json` in the shape of `config.example.json`, with `"setupDone": false`.

Then show a short list of the needed tools: the **Required** ones for the role, plus the optional ones the user picked. Mark each one **ready**, **needs sign-in** or **missing**.

## 4. Connect what is missing

Show the exact commands for the missing tools and ask once, with a multiple-choice question, which ones to run. Run only those. If a command is refused or fails, show it in a `bash` block so the user can run it in a terminal.

| Tool | How |
|---|---|
| Google Calendar, Google Drive | The user adds them at <https://claude.ai/customize/connectors>. |
| Atlassian | `claude mcp add --transport http --scope user atlassian https://mcp.atlassian.com/v2/mcp` |
| Figma | `claude plugin install figma@claude-plugins-official` |
| Slack | `claude plugin install slack@claude-plugins-official` |
| Granola | `claude mcp add --transport http --scope user granola https://mcp.granola.ai/mcp` |
| PostHog | `claude mcp add --transport http --scope user posthog https://mcp.posthog.com/mcp` |
| GitHub | The user runs the command from `README.md`, section "Connect your tools", in their own terminal, with their own token. Never ask for the token in the chat, and never run that command yourself. |
| Discord | Follow `README.md`, section "Set up Discord". The user installs the Chrome extension and signs in. |

## 5. Sign in

For each tool that needs sign-in, run `claude mcp login <name>`, with the name from `claude mcp list`. It opens the browser. The user signs in there. Never type a password or a code for them. If the command cannot run here, ask the user to type `/mcp` and choose the tool.

## 6. Restart if something was added

A tool added in this session may not load until a new session. If a tool is connected but this session cannot use it, ask the user to exit, start `claude` again and type `/worklight setup`. The saved answers stay, so do not ask them again.

## 7. Pick the projects

One person can work on several projects at once. Do not ask them to type project keys. List the Jira projects and Confluence spaces their company account can see, put the ones where they have recent or assigned work first, and let them pick all they work on, with a multiple-choice question that allows several answers. If there are too many for one question, show a numbered list in the chat.

Save `projects` (the Jira keys), `projectNames` (`{ "APP": "Booking app" }`), `sources.jiraProjects` and `sources.confluenceSpaces`. Set `ticketBase` to the Jira site plus `/browse/`. A project with only a Confluence space uses the space key.

## 8. Ask what to read

Ask in chat for: the folder where the user works (`workDir`), and the chat channels, Figma files and Confluence spaces to read. Only the sources the user names are ever read.

With two or more projects, ask which project each channel, Figma file and repository belongs to. Save it as `repos[].project` and in `sourceProjects` (`{ "<link>": "APP" }`). Something shared by all projects has no entry.

**Repositories.** Ask every role, designers too: which repositories do you work on? For each one take the GitHub link or the local folder. Ask who changes it, as a multiple-choice question: developers (recommended for app code), designers (for a design or prototype repository), or both. Save each one in `repos` as `{ "name", "url", "path", "changedBy" }`. Leave `url` or `path` empty if the user has none. Do not clone anything without being asked.

Then tell the user in two lines what their role can change and what it can only read, as `SKILL.md`, section **Who can change what**, says.

For Discord, set `chatTool` to `discord` and put the full `https://discord.com/channels/...` links in `chatChannels`.

Ask if they want the desktop app buttons (macOS only). Explain that the buttons let the installed page open Terminal and run Claude Code on their Mac. Default is no.

Set `claudePath` from `command -v claude`.

## 9. Test and finish

Make one small read call to each required tool, and check the account as in **Company accounts only**. If all of them answer from the right account, set `"setupDone": true`, say what was saved and ask if the user wants the first brief now. If one fails, name it and what to do next, and leave `"setupDone": false`.
