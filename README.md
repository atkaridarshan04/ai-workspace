# AI workspace

One place for how I work with coding agents, shared by Claude Code, Codex and others: align first, build in small slices, review in a fresh context, then improve the setup.

| File | For | What it is |
|---|---|---|
| [workflow/WORKFLOW.md](workflow/WORKFLOW.md) | you **and** agents | Which path to take, the steps, and the rules for agents. |
| [workflow/PRINCIPLES.md](workflow/PRINCIPLES.md) | you | Why the workflow is shaped this way: context, effort, determinism, trust, language. |
| [global/CLAUDE.md](global/CLAUDE.md) | agents | The global rules for every session, in any project. `AGENTS.md` beside it is a symlink to it. |
| [skills/docs-diagrams](skills/docs-diagrams/SKILL.md) | agents | How to draw the diagrams in my docs, with the drawing code and logos. |
| [install.sh](install.sh) | you | Links the global rules and my own skills into Claude Code and Codex on a machine. |

**Learning it:** read WORKFLOW.md once, then use the main flow on one real, medium-sized change: `/grill-with-docs` → `/implement` → `/retro`. Add `/to-spec` + `/to-tickets` + `/implement-spec` the first time something doesn't fit in one session. Read PRINCIPLES.md after that; it lands better once you've felt the problems.

## 1. Install the skills

Once per machine. The workflow runs on the open-source [mattpocock/skills](https://github.com/mattpocock/skills) set (MIT). Pick one method per agent; installing twice gives you every skill twice.

| Agent | Command |
|---|---|
| Claude Code | `claude plugin marketplace add mattpocock/skills` then `claude plugin install mattpocock-skills@mattpocock` |
| Codex | `codex plugin marketplace add mattpocock/skills` then `codex plugin add mattpocock-skills@mattpocock` |
| Copilot CLI | `copilot plugin marketplace add mattpocock/skills` then `copilot plugin install mattpocock-skills@mattpocock` |
| Gemini CLI | `gemini skills install https://github.com/mattpocock/skills.git --path skills/engineering` (and again with `--path skills/productivity`) |
| Cursor, OpenCode, Windsurf, others | `npx skills@latest add mattpocock/skills -a <agent>` |

**In Claude Code:**

- If `/grill-with-docs` isn't found, type `/mattpocock-skills:grill-with-docs`.
- Always use the full name for `/mattpocock-skills:code-review`; plain `/code-review` is a different, built-in command.
- Don't also install the copy from Claude's official marketplace. It can lag behind.
- To update: `claude plugin marketplace update mattpocock && claude plugin update mattpocock-skills@mattpocock`, then restart. The [changelog](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md) says when to run setup again.

**In other agents:**

- The trigger may not be `/`; check how yours invokes skills.
- An agent that can't install skills can read them at `https://raw.githubusercontent.com/mattpocock/skills/main/skills/<area>/<name>/SKILL.md` (areas: `engineering`, `productivity`).

## 2. Make the rules global

Once per machine. Clone this repo to `~/personal/ai-workspace` (the docs refer to that path), then run:

```bash
./install.sh
```

It replaces `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md` with links to `global/CLAUDE.md`, keeping backups. After that, edit only `global/CLAUDE.md`; every session started afterwards uses the new version.

It also links every folder in `skills/` into `~/.claude/skills` and `~/.agents/skills`. Run it again after adding a skill.

## 3. Set up a project

Run `/setup-matt-pocock-skills` once in the project. The project's own instructions go in its own `CLAUDE.md` or `AGENTS.md`; don't copy or link the global rules there, or they load twice.

## Use it for one session

On a machine or agent without the global rules, paste:

> Read `~/personal/ai-workspace/workflow/WORKFLOW.md` and follow it as the working process for this task. Tell me which step we're at and suggest the next skill; don't run user-invoked skills yourself.
