# Principles behind the workflow

The ideas that make `WORKFLOW.md` make sense. Read once; the workflow is the part you use daily.

## Tactical vs strategic

AI is excellent at **tactical** programming (solve this task now) and poor at **strategic** programming (keep the codebase good for the next hundred tasks), because it's trained and benchmarked on finishing the task in front of it. Left alone it makes the codebase, which is its own working environment, a little worse each time. Your job shifts to the strategic layer: language, module shape, feedback loops, standards, what to build. Vibe coding (never looking at or caring about the code) fails for this reason, not because the models are weak.

You don't need a CS background; you need to care, and to learn enough vocabulary to steer. `/teach` plus a couple of classic books gets you there (list at the bottom).

## Alignment is the bottleneck

The most common failure is the agent building the wrong thing, because there's a communication gap between what you mean and what you said. A smarter model doesn't close it; the human is the ambiguous one. Hence grilling before building: the time goes in at the start, and implementation then runs almost on rails. The human matters most at two points: **alignment at the start** (grilling, prototype) and **taste at the end** (review, retro). The middle can run without you.

Reduce the agent's **decision space** before it implements. Every decision you leave open is one it can get wrong. Glossary + spec + tickets + prototype leave very little open.

## Shared language (the glossary)

`GLOSSARY.md` is the highest-leverage file in the repo. When the names are agreed, the data model, the table names, the module names and the UI all fall out of them, agents talk concisely, and code reads like the conversation. When the same concept is a "refund" in the DB, a "reversal" in the UI and a "chargeback" in the email, both you and the agent get lost.

Build it incrementally, one hot spot at a time, through grilling. Test contested names against real sentences. Avoid names that collide with framework terms ("component" vs React component) or with existing glossary entries.

**ADRs** (`docs/adr/`) record the *why* that code can't show: decisions that are hard to reverse, surprising without context, and the result of a real trade-off. If any of the three is missing, skip the ADR. They stop future agents from tearing down a fence without knowing why it was built. The glossary and code say what is; ADRs say why. When a decision changes, write a new ADR that lists the old approach under Considered Options, and delete the old one; git keeps it.

## Smart zone and context

Model quality degrades as the context window fills, well before the hard limit. Treat ~150k tokens as the edge of the **smart zone** on current frontier models; past it is the **dumb zone**. The exact number matters less than the instinct: small contexts are smarter, faster and cheaper.

- One ticket ≈ one fresh context.
- Delegate exploration and review to subagents so their reading doesn't fill your main session.
- When a subagent is itself deep into its context, prefer a fresh one for the next problem.
- Once the conversation has been written down (spec, tickets), clearing or compacting is nearly free. Before that, it isn't.
- A messy, hard-to-navigate codebase burns context regardless of size. Navigability is a performance feature.

## Effort level

Most people run too high. More effort on exploration mostly means reading more files, not the right ones, and pushes you into the dumb zone sooner. Default to **medium** for almost everything. Raise it for: verifying its own work (the best place to spend it), web research, performance work, and debugging that needs many attempts.

Don't chase models either. A static model in an improving environment beats a new model in a burning one.

## Determinism beats agents

Whenever a thing can be a script, a lint rule, a type, a test, a hook or a CI job instead of an instruction or an agent, make it that. It works the same way every time and costs no tokens. This applies to:

- enforcing standards (lint rule > sentence in `AGENTS.md`),
- running ticket loops (script > orchestrator agent > you),
- deploying (CI/CD on merge > agent logging into a server).

Keep `CLAUDE.md`/`AGENTS.md` tiny, mostly pointers. Everything in it is pushed into every session. Coding standards belong in `CODING_STANDARDS.md`, which the *reviewer* reads; the implementer already has enough to hold.

## Feedback loops and the trust ladder

An agent can only be trusted as far as it can check itself. Give it: strict types, linters (including custom rules), a fast test suite, runtime access (browser, logs, screenshots), and require **evidence** in PRs, since agents readily say "that probably works" from reading code. Keep the checks fast, or they become the bottleneck.

As the environment gets better you climb the **trust ladder**: from watching every step, to reviewing PRs, to reviewing only one-way doors and sampling the rest. How far you climb depends on the domain: personal software can go high; finance, medical, or anything with real users should review one-way doors and security carefully.

- **Two-way door**: merge, dislike, revert. Review lightly.
- **One-way door**: data migrations or deletion, emails sent, public releases, security exposure. Review hard.

The `code-review` skill checks standards and spec, not security. If security matters, add a security review step (many harnesses ship one, e.g. Claude Code's `/security-review`).

## Deep modules and good tests

Aim for **deep modules**: a lot of behaviour behind a small interface. Tests go through that interface (the **seam**), so you can rewrite the inside without touching the tests, and "turn the lights off" inside modules you trust. Lots of tiny shallow modules each with its own tiny test is churn, not safety. `/improve-codebase-architecture` moves an existing codebase in this direction a bit at a time; there's no perfect end state, only steady push-back against slop.

## Comments as a smell

Agents often use comments as a fig leaf for workarounds, and as notes-to-self that go stale. When you see an explanatory comment, ask whether the code should be designed differently, whether it belongs in an ADR or a test name, or whether it can just go. Some teams ban comments in selected folders; take the question, not necessarily the ban.

## Prefer soft limits on automation

Automating more of the loop (issue → agent → PR → merge) is a "software factory". It amplifies whatever environment you have, so put the brakes in first: checks, evidence, door classification, sampling. Keep retro's fixes human-approved.

## Further reading

*A Philosophy of Software Design* (Ousterhout) · *The Pragmatic Programmer* (Thomas & Hunt) · *Working Effectively with Legacy Code* (Feathers) · *Refactoring* (Fowler) · *Extreme Programming Explained* (Beck) · *Domain-Driven Design* (Evans, the opening chapters on language). For the AI terms used here: `https://www.aihero.dev/ai-coding-dictionary`.
