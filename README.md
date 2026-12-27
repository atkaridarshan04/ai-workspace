# AI workspace

One place for how I work with coding agents, shared by Claude Code, Codex and others: align first, build in small slices, review in a fresh context, then improve the setup.

| File | For | What it is |
|---|---|---|
| [workflow/WORKFLOW.md](workflow/WORKFLOW.md) | you **and** agents | Which path to take, the steps, and the rules for agents. |
| [workflow/PRINCIPLES.md](workflow/PRINCIPLES.md) | you | Why the workflow is shaped this way: context, effort, determinism, trust, language. |
| [global/CLAUDE.md](global/CLAUDE.md) | agents | The shared rules, for every project that loads them. `AGENTS.md` beside it is a symlink to it. |
| [install.sh](install.sh) | you | Optional: makes the shared rules global on a machine. |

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

## 2. Use it in a project

Clone this repo to `~/personal/ai-workspace` (the docs refer to that path). Then, in the root of the project:

```bash
echo '@~/personal/ai-workspace/global/CLAUDE.md' > CLAUDE.local.md
[ -e AGENTS.md ] || ln -s ~/personal/ai-workspace/global/CLAUDE.md AGENTS.md
[ -e CLAUDE.md ] || echo "# $(basename "$PWD")" > CLAUDE.md
printf '/CLAUDE.local.md\n/AGENTS.md\n' >> "$(git rev-parse --git-path info/exclude)"
```

| File | What it does | In Git? |
|---|---|---|
| `CLAUDE.local.md` | Loads the shared rules in Claude Code | No |
| `AGENTS.md` | Symlink that loads them in Codex and others | No |
| `CLAUDE.md` | The project's own instructions | Yes |

Then run `/setup-matt-pocock-skills` once in the project.

- **`CLAUDE.md` must exist before setup.** Without it, setup follows the symlink and writes the project's settings into the shared rules.
- **If the project already has its own `AGENTS.md`,** it is kept. Add a pointer to the shared rules in it, and leave `/AGENTS.md` out of the last command.
- **To change the shared rules,** edit only `global/CLAUDE.md`. Every project that loads them picks up the change in its next session.

## Other ways to use it

**For one session,** paste:

> Read `~/personal/ai-workspace/workflow/WORKFLOW.md` and follow it as the working process for this task. Tell me which step we're at and suggest the next skill; don't run user-invoked skills yourself.

**For every project on a machine,** run `./install.sh`. It replaces `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md` with links to the shared rules, keeping backups.
