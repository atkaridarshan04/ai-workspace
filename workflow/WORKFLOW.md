# The workflow: idea → ship

How to take a change from idea to merged code with a coding agent and a set of agent skills. It says which skill comes when; how each one works is in its own `SKILL.md`, which wins if the two disagree. The reasons are in `PRINCIPLES.md`, installation in `../README.md`.

## Rules for the agent

- **The human decides.** They can skip or shorten any step. If they tell you to just do it, do it.
- **Their rules win.** `CLAUDE.md`/`AGENTS.md` override this file and the skills. `/implement` commits, and `/implement-spec` can push and open a PR: if their rules require confirmation, settle whether a PR is wanted before a long run, and ask again at the push itself.
- **Skills you may start yourself:** `tdd`, `code-review`, `pr`, `diagnosing-bugs`, `prototype`, `domain-modeling`, `codebase-design`, `research`, `wizard`, `grilling`, `writing-for-agents`. Suggest any other skill as the next step and wait for the human to start it.
- **`code-review` means the skill from this set.** In Claude Code use `mattpocock-skills:code-review`; plain `/code-review` is an unrelated built-in.
- **No skills installed?** Read the skill's `SKILL.md` and follow it; `../README.md` says where to find them.
- **Repo not set up?** If there is no `## Agent skills` block in `CLAUDE.md`/`AGENTS.md`, ask the human to run `/setup-matt-pocock-skills` before the first engineering skill. If the repo has no `CLAUDE.md` and its `AGENTS.md` is a symlink, create a `CLAUDE.md` first: otherwise setup writes this repo's settings into the shared rules.
- **Use the repo's language.** Read `GLOSSARY.md` and the relevant ADRs in `docs/adr/` first, and use those terms everywhere. If they don't exist, carry on.
- **Start subagents with a fresh context**, not a fork of this conversation.

## Which path?

| Situation | Path |
|---|---|
| Tiny, obvious change | Just ask the agent |
| Broken, flaky or slow | `/diagnosing-bugs` → `/retro` |
| Raw issues from other people | `/triage` → `/implement` |
| Too big and foggy to plan in one session | `/wayfinder` → `/to-spec` → as below |
| **Any other change** | **The main flow** |

When unsure, start with `/grill-with-docs`. `/ask-matt <question>` helps pick a skill.

## The main flow

```
/grill-with-docs ─┬─ fits in this session ─► /implement ───────────────────────────┬─► PR + human review ─► /retro
                  └─ too big ─► /to-spec ─► /to-tickets ─► /implement(-spec) ──────┘
```

1. **Align: `/grill-with-docs <problem>`.** Human: describe the problem, not the solution. Agent: don't build until the human confirms a shared understanding. If a question can only be settled by seeing or running something, use `/prototype`. With no repo, use `/grill-me`.
2. **One session or many?** If the work fits in what's left of the smart zone (about 150k tokens of context), `/implement` right here. If not, do step 3.
3. **Plan: `/to-spec`, then `/to-tickets`.** Stay in the same session until the tickets exist; `/compact` between steps only if it is nearly full.
4. **Build.** Where there is no test suite, use the strongest check the project has (build, lint, validation, dry run). Pick one:
   - `/implement <ticket>` for each ticket, with `/clear` between them: most control.
   - `/compact`, then `/implement-spec <spec>`: subagents build all the tickets on one branch while you're away.
   - A script that feeds tickets to headless agent runs: cheapest per run, once the other two feel routine.
5. **PR and human review.** Review as hard as the change is to undo:
   - **Easy to revert, small impact:** a light look.
   - **Hard to undo** (migrations, deletion, external side effects, security): try to break it.
   - **Touches auth, secrets, network exposure or permissions:** add a security review; `code-review` doesn't cover it.
   - **Huge:** split into stacked PRs, with the hard-to-undo part alone at the end.
6. **Learn: `/retro`.** Run it before `/clear`, after a build, a bug fix or a session that went badly. Leave review comments on the PR and ask it to include them. Turn mechanical mistakes into automated checks that fail only on new violations, and judgement calls into `CODING_STANDARDS.md`. The human approves each improvement.

## Between phases: what to do with the session

Decide between phases (align, build, review), not in the middle of one. The first that fits wins:

1. **Continue** if the next phase needs this conversation, or there is plenty of room left.
2. **`/clear`** if nothing here matters for what's next.
3. **`/handoff`** if the work moves to another agent, directory or person.
4. **Subagent** if the next task needs no steering.
5. **`/compact <what's next>`** otherwise.
