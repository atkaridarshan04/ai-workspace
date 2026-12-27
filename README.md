# AI workspace

One place for how I work with coding agents, shared by Claude Code, Codex and others: align first, build in small slices, review in a fresh context, then improve the setup.

| File | For | What it is |
|---|---|---|
| [workflow/WORKFLOW.md](workflow/WORKFLOW.md) | you **and** agents | Which path to take, the steps, and the rules for agents. Point agents here. |
| [workflow/PRINCIPLES.md](workflow/PRINCIPLES.md) | you | Why the workflow is shaped this way: context, effort, determinism, trust, language. |
| [global/CLAUDE.md](global/CLAUDE.md) | agents | Global rules for every session. `AGENTS.md` beside it is a symlink to it. |
| [install.sh](install.sh) | you | Links the global rules into `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`, backing up what was there. |

**Learning it:** read WORKFLOW.md once, then use the main flow on one real, medium-sized change: `/grill-with-docs` → `/implement` → `/retro`. Add `/to-spec` + `/to-tickets` + `/implement-spec` the first time something doesn't fit in one session. Read PRINCIPLES.md after that; it lands better once you've felt the problems.

## Set up a machine

Clone to `~/personal/ai-workspace` (the docs refer to that path), then run `./install.sh`. Edit only `global/CLAUDE.md`; every agent picks up the change in its next session.

## Install the skills

The workflow runs on the open-source [mattpocock/skills](https://github.com/mattpocock/skills) set (MIT). Its name appears in the commands below and in `/setup-matt-pocock-skills` and `/ask-matt`, because those are the real command names.

Pick one method per agent (installing twice gives you every skill twice).

| Agent | Command |
|---|---|
| Claude Code | `claude plugin marketplace add mattpocock/skills` then `claude plugin install mattpocock-skills@mattpocock` |
| Codex | `codex plugin marketplace add mattpocock/skills` then `codex plugin add mattpocock-skills@mattpocock` |
| Copilot CLI | `copilot plugin marketplace add mattpocock/skills` then `copilot plugin install mattpocock-skills@mattpocock` |
| Gemini CLI | `gemini skills install https://github.com/mattpocock/skills.git --path skills/engineering` (and again with `--path skills/productivity`) |
| Cursor, OpenCode, Windsurf, others | `npx skills@latest add mattpocock/skills -a <agent>` |

Then run `/setup-matt-pocock-skills` once in each repo. An agent that can't install skills can read them directly at `https://raw.githubusercontent.com/mattpocock/skills/main/skills/<area>/<name>/SKILL.md` (areas: `engineering`, `productivity`).

The Claude Code command installs from the skills repo itself because the copy in Claude's official marketplace can lag behind. Don't install both.

**To update Claude Code:** `claude plugin marketplace update mattpocock && claude plugin update mattpocock-skills@mattpocock`, then restart. Check the [changelog](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md) for notes telling you to re-run `/setup-matt-pocock-skills`.

As a Claude Code plugin the skills are namespaced, so if `/grill-with-docs` isn't found, type `/mattpocock-skills:grill-with-docs`. Always use the full name for `/mattpocock-skills:code-review`, because plain `/code-review` is a different, built-in Claude Code command. Other agents may use a different trigger than `/`; check how yours invokes skills.

## Pointing an agent at this

Per session, paste:

> Read `~/personal/ai-workspace/workflow/WORKFLOW.md` and follow it as the working process for this task. Tell me which step we're at and suggest the next skill; don't run user-invoked skills yourself.

Permanently, add this to a repo's `CLAUDE.md` or `AGENTS.md` (Codex and most other agents read `AGENTS.md`):

```markdown
## Working process

For any non-trivial change, follow `~/personal/ai-workspace/workflow/WORKFLOW.md`.
```

Keep it a pointer; don't paste the workflow into the file, since that would load it into every session.
