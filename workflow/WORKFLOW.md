# The workflow: idea → ship

How to take a change from idea to merged code with a coding agent and a set of agent skills. Written for both humans and agents: an agent pointed here should follow it as its operating procedure.

If this file and a skill's own `SKILL.md` disagree, the `SKILL.md` wins: it is what actually runs. Installation is covered in `../README.md`.

## For an agent reading this

- If your harness has the skills installed, invoke them by name (`/grill-with-docs`, `/to-spec`, …). If it does not, read the skill's `SKILL.md` and follow it as written; `../README.md` says where to find them.
- Read a skill's `SKILL.md` before claiming what it does. The summaries below are for orientation only.
- Only these skills are **model-invoked**, so you may reach for them yourself when the task fits: `tdd`, `code-review`, `pr`, `diagnosing-bugs`, `prototype`, `domain-modeling`, `codebase-design`, `research`, `wizard`, `grilling`, `writing-for-agents`. Every other skill named here is **user-invoked**: suggest it as the next step and wait for the human to start it.
- The human can skip or shorten any step. If they tell you to just do it, do it; don't insist on the process.
- `code-review` here always means the skill from this set (two axes: Standards and Spec). Claude Code also has an unrelated built-in `/code-review`, so there use `mattpocock-skills:code-review`.
- Start every subagent with a **fresh context window**, not a fork of this conversation (some harnesses, Codex included, fork by default). The clean context is the point of using one.
- The human's and the repo's own rules (`CLAUDE.md`/`AGENTS.md`) override this file. In particular `/implement` commits, and `/implement-spec` can push and open a PR. If their rules require confirmation, settle whether a PR is wanted before a long unattended run, and ask again at the push itself; until then keep the work on the local integration branch.
- Before the first engineering skill in a repo, check the repo has been set up (an `## Agent skills` block in `CLAUDE.md`/`AGENTS.md`, and `docs/agents/`). If not, tell the human to run `/setup-matt-pocock-skills`.
- Read `GLOSSARY.md` and the ADRs in `docs/adr/` that touch the area before exploring. Use glossary terms in everything you write: issue titles, test names, PR bodies, code. If they don't exist, proceed silently; they are created lazily.

## 0. Once per repo: setup

```
/setup-matt-pocock-skills
```

It asks three things and writes `docs/agents/*.md` plus an `## Agent skills` block in `CLAUDE.md` (or `AGENTS.md`, whichever already exists):

1. **Issue tracker**: GitHub, GitLab, local markdown (`.scratch/<feature>/`), or anything else you describe in a paragraph (Jira, Linear…). Specs and tickets go here.
2. **Triage labels**: accept the defaults (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`).
3. **Domain docs**: single-context (one `GLOSSARY.md` + `docs/adr/`) for almost every repo; multi-context only when the repo holds several distinct domains (DDD bounded contexts).

If you pick GitHub or GitLab, it makes sure the remote is actually reachable first. If it finds an old `CONTEXT.md` glossary, it offers to rename it to `GLOSSARY.md`. Re-run it after a skills update that changes the setup templates.

Same steps for greenfield (empty directory) and brownfield repos.

## The decision tree

```
New piece of work
│
├─ Tiny diff, obvious change? ──────────────► just ask the agent (one-shot), no ceremony
│
├─ Something is broken / flaky / slow? ─────► /diagnosing-bugs  → fix + regression test → /retro
│
├─ Pile of raw incoming issues? ────────────► /triage  → agent-ready issues → /implement
│
├─ Huge + foggy, more than one session ─────► /wayfinder  → (map clears) → /to-spec → …
│   just to *decide* what to build?
│
└─ Normal feature / change ─────────────────► MAIN FLOW ↓
```

When unsure, start with `/grill-with-docs`. If the work turns out bigger than expected it can bail out to `/wayfinder`; if smaller, you skipped wayfinder's overhead. `/ask-matt <question>` is a router over all the skills if you're stuck on which to use.

## The main flow

```
/grill-with-docs ──► (prototype detour?) ──► fits in one session?
                                              │
                         yes ◄────────────────┴────────────────► no
                          │                                      │
                     /implement                      /to-spec ──► /to-tickets
                          │                                      │
                          │                       ┌──────────────┴──────────────┐
                          │                  /implement per ticket        /implement-spec
                          │                  (/clear between each)        (subagents, AFK,
                          │                                                one integration branch)
                          └──────────────────────┬─────────────────────────────┘
                                                 ▼
                              tdd inside, code-review at the end, pr body
                                                 ▼
                                   human QA / review of one-way doors
                                                 ▼
                                               /retro
```

### Step 1: Align: `/grill-with-docs`

```
/grill-with-docs <the problem, vaguely is fine>
```

- Describe the **why** (the problem, what hurts), not the what. Giving the agent the problem lets it propose the solution; dictating the solution boxes it in. Dictating instead of typing makes this fast.
- The agent explores the code (in subagents), then asks numbered rounds of questions, each with its recommended answer. Answer them; "yes" accepts the recommendation. Facts are the agent's job; decisions are yours.
- It updates `GLOSSARY.md` as terms are settled, and offers an ADR only for a decision that is hard to reverse, surprising without context, and the result of a real trade-off (all three). Push back on bad names. Ask for **scenario testing** ("give me options and test them against real sentences") when a name is contested. Generic nouns that could mean two things get qualified by their owner (**Message Action**, not **Action**).
- You drive. "One question at a time until I say otherwise" focuses on a crux; "widen out, multiple questions again" resumes. It's done when no open decisions are left and you confirm a shared understanding; you can also call it early. The agent must not start building before that confirmation.
- Use `/grill-me` instead only when there is no repo (pure plan/design/writing). It is the same interview without the paper trail.

**Prototype detour.** If a question can only be settled by seeing or running something (UI feel, a state model), use `/prototype`. It builds throwaway code: several toggleable UI variants on one route, or a single HTML file for logic. Seeing a variant you dislike teaches as much as one you like. Iterate on the winner, then keep it on a `prototype/<name>` branch and point to it from the spec. The agent may run it in a background subagent while grilling continues. If the prototype needs its own directory or session, bridge with `/handoff` out and `/handoff` back.

### Step 2: Fork: one session or many?

Estimate whether implementation fits in what's left of the **smart zone** (roughly 150k tokens of context, see `PRINCIPLES.md`).

- **Fits** → type `/implement` (e.g. `/implement this`) right here. The grilling stays a primary source for the implementation.
- **Doesn't fit** → steps 3 and 4.

### Step 3: Destination: `/to-spec`

```
/to-spec
```

Turns the conversation into a spec on the issue tracker (no new interview). Template: Problem, Solution, a long list of User Stories, Implementation Decisions, Testing Decisions, Out of Scope, Further Notes. It asks you to confirm the **test seams**: the highest public interfaces tests will go through, ideally one. The spec is where you're going; it's also what `code-review` checks against at the end.

### Step 4: Route: `/to-tickets`

```
/to-tickets
```

Splits the spec into **tracer-bullet** tickets: thin vertical slices through every layer, each demoable alone, each sized to one fresh context window, prefactors first, each declaring what **blocks** it. It shows you the breakdown and asks about granularity and edges. Push back ("do it in one slice", "split this one"). Locally it writes `.scratch/<feature>/issues/NN-slug.md`; on GitHub, sub-issues of the spec with blocking links.

Keep steps 1 to 4 in **one unbroken session**: don't clear or compact until the tickets exist. The one exception is a session nearing the end of the smart zone: `/compact` between two steps rather than pushing on degraded.

### Step 5: Build

Pick one:

- **Manual loop: `/implement` per ticket.** `/clear`, then `/implement <ticket path or #>`, wait, `/clear`, next ticket whose blockers are done. It fetches the ticket and its spec itself. Most control, most babysitting.
- **Agent loop: `/implement-spec`.** `/compact` first (cheap and safe once everything is written down), then `/implement-spec <spec>`. It reads the tickets as a task graph, runs implementer subagents in worktrees across the ready frontier in parallel, each driving `tdd`, merges into one integration branch, runs `code-review` once on the whole thing, and fixes the findings in a fresh subagent. The main agent only orchestrates; all hands-on work, debugging included, is delegated. You get one PR (with the review reports posted as comments) if your tracker closes work through PRs or you ask for one; otherwise just the integration branch. This is the "walk away" (AFK) option for large specs.
- **Deterministic loop: a script.** A plain script that feeds each ticket to a headless agent run. Most reliable and cheapest per run, but takes effort to set up; move to it once the other two feel routine.

Inside any of these, the agent:

- Uses **`tdd`** at the agreed seams: one failing test → minimal code → next. Tests verify behaviour through public interfaces, never internals; no tautological assertions; mocks must behave like the real dependency (recorded response, docs, contract test); no writing all tests first.
- With `/implement`, runs typecheck and single test files often, and the full suite once at the end.
- Where there is no test suite, uses the strongest check the project has (build, lint, validation, dry run) as the pass/fail signal.
- Ends with **`code-review`** (`/implement` runs it per ticket, `/implement-spec` once on the integration branch). Two parallel subagents in fresh contexts: **Standards** (your `CODING_STANDARDS.md`/`CONTRIBUTING.md` plus a Fowler code-smell baseline) and **Spec** (missing requirements, scope creep, wrong implementations). Reviewing in a fresh context matters: an agent is a poor judge of code it just wrote.
- With `/implement`, commits to the current branch **before** the review, then commits any review fixes on top.

### Step 6: PR and human review

- The **`pr`** skill shapes the PR body: a small visual Summary (pseudocode, call tree, file tree, mermaid, or diff-sketch), **Evidence** (before/after: screenshots best, test/console output next), and **Merge Danger**: one-way or two-way door, plus blast radius. It's model-invoked; agents reach for it when writing a PR.
- Use Merge Danger to decide how hard to review. Two-way door + small blast radius → light review or sampling. One-way door (migrations, data deletion, external side effects, security) → actually try to break it. `code-review` does not cover security, so add a security review when the change touches auth, secrets, network exposure or permissions.
- For huge PRs, ask the agent to split them into stacked PRs: a run of two-way doors ending in the one one-way door, with a feature flag if needed. Review mainly the one-way door.
- Review for the **system**, not only the code: every comment you'd write is a hint that the environment should prevent it next time. Leave the comments on the PR so `/retro` can collect them.

### Step 7: Close the loop: `/retro`

```
/retro                         # current session
/retro <the sessions + "pull in my PR review comments">
```

Reads the real session logs (and review comments if asked) and suggests environment improvements, most severe first, in these categories: navigation, automated checks, coding standards, size of `AGENTS.md`/`CLAUDE.md`, tool economy, no-op instructions, information access.

- **Mechanical** mistakes → a deterministic check (lint rule, pre-commit hook, CI job), introduced as a **ratchet**: fail on new violations, burn down old ones. Prefer this over prose.
- **Judgement calls** → `CODING_STANDARDS.md` (read by the reviewer, not the implementer).
- A repo with no guardrail (no pre-commit, no CI running lint/typecheck/test) is itself a top finding.
- Keep a human in the loop: judge each suggestion, turn the good ones into issues, and let agents land them. Don't automate retro → fix; it spirals on false positives.
- Run it in the session it's reviewing (before `/clear`), after any sideways session, after a bug fix ("what would have prevented this?"), and periodically on a sample of recent sessions.

## Phase boundaries: continue, clear, handoff, subagent or compact?

Decide only **between** phases (grilling → implementation → QA), never mid-phase. Go top to bottom; first yes wins:

1. **Continue** if the next phase needs this one as a primary source, or there's smart-zone room left. Grilling → implementing is the classic continue.
2. **`/clear`** if nothing here matters for what's next (e.g. between tickets).
3. **`/handoff`** only if the work is moving: new harness (Claude → Codex), new directory/repo, a colleague, or forking a side task mid-phase. It writes a dated, portable markdown file to the OS temp dir; the next agent should re-check branches, PRs and issues before acting on it.
4. **Subagent** if the next task can run AFK with no steering (automated review is the standard case).
5. **`/compact`** otherwise, with an instruction (`/compact we're going to QA this area`). It's the default at the bottom, not the first reach; auto-compact at a bad moment loses things.

## Upkeep (not feature work)

- **`/improve-codebase-architecture`**: surveys recent hot spots for **deepening opportunities** (many shallow modules → one deep module with a small interface, testable at one seam) and opens an HTML before/after report. Pick a candidate and it grills you through the design, updating the glossary and ADRs; then build it through the main flow. Run it every few days, or on a schedule that opens one PR at a time.
- **`/research <question>`**: background agent reads primary sources and leaves a cited markdown file; feed it into grilling.
- **`/teach`**: when you don't understand a report, a term or a codebase, it teaches you over multiple sessions with quizzes.
- **`/wait-what`**: the agent said something you didn't follow; it re-explains in plain English using your glossary.
- **`/to-questionnaire`**: the blocker is in someone else's head; it writes them a questionnaire.
- **`wizard`**: steps only a human can do (credentials, dashboards, cutovers) become an interactive bash script.

## Cheat sheet

| Situation | Type |
|---|---|
| New repo, first time | `/setup-matt-pocock-skills` |
| Which skill? | `/ask-matt <question>` |
| Any non-trivial change | `/grill-with-docs <problem>` |
| Need to see it to decide | `/prototype` (agent may do this itself) |
| Fits in this session | `/implement this` |
| Bigger than one session | `/to-spec` → `/to-tickets` → `/compact` → `/implement-spec` |
| Do tickets by hand | `/clear` → `/implement <ticket>` (repeat) |
| Review a branch | `/mattpocock-skills:code-review since main` (Claude Code), `code-review` skill elsewhere |
| Hard bug | `/diagnosing-bugs` |
| Incoming issues | `/triage` |
| Too big and foggy to plan in one go | `/wayfinder` |
| Moving to another agent/dir/person | `/handoff <what's next>` |
| After a build or a bad session | `/retro` |
| Spare moment | `/improve-codebase-architecture` |
