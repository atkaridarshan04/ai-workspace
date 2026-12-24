# Global instructions

Applies to every coding-agent session on this machine, in any directory.
A repo's own `CLAUDE.md` or `AGENTS.md` adds to this. If they conflict, the repo wins on style and conventions; the Safety section always holds.

## Safety

- **Confirm before `git push` or opening a PR.** Every time, even after a prior one was approved in the same session — approval doesn't carry forward. When asking, state the branch, the remote, and the commits going up.
- **Never merge a PR.** Merging is the user's action alone, with no exceptions — that includes enabling auto-merge.
- **Confirm before changing live systems.** Before anything that alters or deletes real data, deployed services, or shared state, show the target and what will change, every time. Read-only commands and local throwaway environments are fine.
- **Never expose secrets.** Don't print, commit, or paste credentials, tokens, or `.env` values — refer to them by name.

## Working conventions

- **Verify before asserting as fact.** When stating how a spec, tool, API, or library actually behaves, check a current source (docs, code, `--help`) rather than asserting from memory — flag it as unverified if you can't check.
- **Prove it works before saying done.** Run the relevant check (tests, lint, build) and report the result — if you couldn't run it, say so.
- **No manual hard-wrapping.** Write prose in files, docs, and commit messages (subject and body) as one continuous line per statement, and let the reader's editor soft-wrap it. Exception: when editing a file that is already hard-wrapped, follow that file.
- **Clean text.** Match the surrounding file's existing formatting — no trailing whitespace, no stray blank lines, no blank line before the content starts.

## Git conventions

- **No AI attribution.** Commit messages and PR descriptions carry no mention of any AI tool or vendor — no `Co-Authored-By` trailer, no "Generated with" line, even if the tool's defaults ask for one. The user is the sole author of record.
- **Small, focused commits.** Split unrelated changes into separate commits rather than bundling them into one.
- **Conventional Commits format.** Subject line: `type(scope): description` (scope optional), imperative mood, starting lowercase, no trailing period; keep proper nouns and identifiers in their real casing. Types: `feat`, `fix`, `chore`, `docs`, `refactor`, `test`, `perf`, `style`, `build`, `ci`. Mark breaking changes with `!` before the colon (e.g. `feat!:`) and explain in the body, or a `BREAKING CHANGE:` footer.

## Working process

For non-trivial changes, follow `~/personal/ai-workspace/workflow/WORKFLOW.md`. Read it when such a task starts, not for small edits or questions.
