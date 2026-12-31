---
name: docs-diagrams
description: Draw animated light and dark SVG diagrams for a repo's README and docs, in the user's own style. Use when the user asks for a diagram, drawing or picture in docs, asks to replace a Mermaid diagram, or asks for the same diagrams as in another repo.
---

# Diagrams for docs

## Steps

1. Read the docs, code and config of the repo first.
2. Suggest a short list of drawings: where each goes, the one point it makes, and what it replaces. Say which existing diagrams should stay. Wait for the user's OK.
3. Draw a preview in light and dark and show it to the user. Change nothing in the repo yet. Wait for the user's OK.
4. Put the drawings in the docs, check them, and commit. Ask before every push, and never merge.

## When to draw

- Draw only when a picture explains something better than the text: an order of steps, a choice, a story in time, or who can do what.
- One drawing makes one point. Never draw the same thing twice across the docs.
- Keep small, clear Mermaid diagrams. Don't add pictures for decoration.

## Correctness

- Check every arrow, number and name against the real code or config, not only the docs.
- If something is left out to keep the drawing small, say so in a sentence next to it.
- Say it clearly when something is simulated or not deployed yet.
- Fix docs that are wrong. List broken config, don't change it silently.

## Look

- SVG, 1100 px wide, one light and one dark file, on GitHub's own background colours.
- The title says the point, not the topic: "The version comes last, so it always means a signed image", not "CI pipeline".
- Simple English and few words. Text is 18 to 20 px, the title 27 px.
- Thin grey frames. Use colour only for what matters: green for success, red for stopped or refused, blue for automatic steps, orange or purple for a second path, grey for the rest.
- Real tool logos from `icons/`, a plain icon otherwise. Ask before downloading one.
- Number the steps when the order matters. No line runs through text.

## Animation

- Small dots follow the arrows slowly, about 170 px per second.
- One run after another, in the real order. Dots start together only when an arrow splits.
- No dots when the reader has reduced motion turned on.

## Putting it in the docs

Save the files in `docs/images/` as `<name>-light.svg` and `<name>-dark.svg`, and use this. The alt text tells the whole story for someone who can't see the picture.

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/<name>-dark.svg">
  <img alt="What the drawing shows, in full sentences." src="docs/images/<name>-light.svg">
</picture>
```

- Paths are relative to the Markdown file.
- For repos shown in Backstage, use the README, because the portal may not show these pictures on its docs pages.
- Check that a docs change doesn't trigger a release. In `helm-charts`, any change under `charts/service/` needs a new chart version.

## Checks before the commit

- Look at every drawing in light and dark at 838 px wide, the width of a GitHub README.
- With reduced motion on, no dots show.
- The SVG files are valid (`xmllint --noout`), and all links in the docs work.
- The repo's own tests pass.
- No work names, account IDs, emails or secrets in the files, and the git identity of the repo's existing commits. A fresh clone may pick up the work email.
- Conventional Commits, for example `docs: show why the version tag comes last`. No AI attribution.

## Using the code

The code needs only Python 3. Write one script per repo in `drawings/`, starting from an existing one: `shared_ci_actions.py` is the shortest. Keep `kit.py` as it is unless every diagram should change, so all diagrams look the same.

Run the scripts from a temporary folder, not from this one. They write to `out/` in the current folder, and `preview.py` puts the drawings on one page, `preview.html`.

```bash
python3 <this folder>/drawings/<repo>.py
python3 <this folder>/preview.py <name> <name>
```

Commit the new script here too, so the drawing can be changed later.

| Call | Draws |
|---|---|
| `p = P(name, title, description)` | A new drawing. The description is also the alt text |
| `p.node(x, y, icon, name, sub, n)` | A logo tile with a name, a small line (`\|` starts a new one) and a step number |
| `p.card(x, y, w, h, name, *lines, c='cg')` | A text box: `cg` green, `cr` red, `cb` blue, `cp` purple frame |
| `p.box(x, y, w, h, title)` | A large frame around a group |
| `p.line('M126 170H213', 'g')` | An arrow. Colours: `k` grey, `b` blue, `g` green, `r` red, `o` orange, `p` purple. Only straight `M`, `H` and `V` paths |
| `p.text(x, y, text, 'tr')` | Loose text, here in red |
| `p.run(('g', 'M126 170H213'))` | A dot along a path. Each `run` starts after the one before |
| `p.save(height)` | Writes the light and dark file |

Plain icons for things without a logo are the names in `SHAPES` in `kit.py`; `person` draws a user.
