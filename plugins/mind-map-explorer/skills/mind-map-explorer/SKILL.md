---
name: mind-map-explorer
description: Builds an interactive, emoji-labelled mind map page for any topic (film, book, subject, project, event) with collapsible branches, branch filters, a docked details panel, and on-demand "explore deeper" and "ask Claude" that grow new nodes live. Use when the user asks for a mind map, idea map or expandable topic map.
metadata:
  author: Gufran Khurshid
---

# Mind map explorer

Author: Gufran Khurshid

This skill makes a single HTML page: a two-sided mind map with the topic in the centre and 2–6 colour-coded branches. You write the content as a JSON spec, and a small Python build script turns it into the finished page. The script is in `references/build-script.md` and the page template is in `references/template.md`. Don't hand-edit the template for each map.

What the page does, with no extra code from you:
- **Map:** each node is a pill with an emoji and a short name. Branches open and close with ➕/➖ badges, and the canvas pans and zooms.
- **Controls:** a filter button for each branch, plus Expand all, Collapse all, Reset view and Clear explored.
- **Details panel:** docked at the bottom and collapsed until the user opens it. It shows the node's branch, level, sub-node count, path and any custom properties, then the summary, a collapsible "Detailed description" and a history of questions and answers.
- **Grow on demand:** a ✨ badge on every leaf, and an "Explore deeper" button for any node, ask Claude for 3 new child nodes. The question box asks Claude about the node: the answer appears in the panel, and 3 related nodes are added. New nodes can themselves be explored, without limit.
- **Saved per viewer:** explored nodes and questions with answers are kept in the viewer's browser (localStorage).
- **Themes:** light and dark mode both work, and motion is turned off for viewers who prefer reduced motion.

## Workflow

1. **Gather the content.** For anything factual or current, research first, using web search where available. Note which facts you are confident of. If a fact is unsure, leave it out or phrase it as an interpretation. Never put in song lyrics or long quotes.
2. **Design the outline.**
   - 3–5 branches suit most topics: for a film, Themes, Timeline, Characters, Symbols; for a subject, Concepts, Process, People, Applications.
   - Each branch has 2–5 children, and the whole map is 2–4 levels deep. Aim for about 30–60 nodes, because users grow the rest live.
   - Put roughly equal weight on the left and right sides.
3. **Write the spec** in the format below. Every node needs an emoji, a name of 40 characters or fewer (2–5 words is best), and a one-sentence summary `t`. Give most nodes a detail `x` of 2–4 sentences. Use `p` for real properties, such as an actor, a date, a formula or an owner.
4. **Build:**
   1. Read `references/build-script.md` and save its Python code block, unchanged, as `build.py` in your working folder.
   2. Save the spec as `spec.json` in the same folder.
   3. Run `python3 build.py --skill-dir <skill base directory> spec.json out.html`. Use the base directory shown when this skill loaded; the script reads the template from it.
   4. If it reports problems, fix the spec and run it again.
5. **Check it if you can.** Open the page in a headless browser, for example Playwright. Click Expand all and look for overlaps or errors. d3 loads from cdnjs, so offline you may need to point that request at a local copy (`npm i d3@7.8.5`).
6. **Deliver it:**
   - **Artifact tool available (claude.ai):** publish `out.html` as an artifact. Then declare the `sample` capability (`{"sample": {}}`) so ✨ explore and Ask work. If explore or ask is used without it, the page shows a message saying Claude isn't available.
   - **No artifact tool:** send the HTML file. Tell the user that explore and Ask only work when the page runs as a Claude artifact; the map itself works anywhere.

To change an existing map, edit the spec and rebuild it, rather than patching the generated HTML.

## Spec format

```json
{
  "title": "3 Idiots mind map",
  "heading": "🎓 3 Idiots: chase excellence",
  "topic": "the 2009 Hindi film \"3 Idiots\", directed by Rajkumar Hirani",
  "angles": "specific scenes, character motivations, paraphrased dialogue, real-world context, or interpretations",
  "search": "Optional 2-4 sentence description of the page (under 600 characters).",
  "storeKey": "optional-slug-for-saved-explorations",
  "root": {"e": "🎓", "n": "3 Idiots: Chase excellence", "t": "One-sentence summary.", "x": "Optional longer detail."},
  "branches": [
    {
      "k": "themes",
      "label": "Themes",
      "e": "💡",
      "color": ["#2f6fb5", "#7db3ec"],
      "side": "right",
      "node": {
        "e": "💡", "n": "Core themes", "t": "The ideas the film argues for.",
        "c": [
          {"e": "📚", "n": "Understanding vs rote", "t": "...", "x": "...",
           "c": [{"e": "⚙️", "n": "Machine definition scene", "t": "...", "x": "..."}]}
        ]
      }
    }
  ]
}
```

Field notes:
- `topic`: a phrase that completes "a mind map about …". Claude sees it on every explore or ask call, so make it specific (include the year or author where that helps).
- `angles`: what new nodes may cover. Tailor it to the topic. It's optional.
- `k`: a lowercase slug that is unique for each branch.
- `color`: a `[light, dark]` pair of hex colours. If you leave it out, a built-in palette is used.
- `side`: `right` or `left`. If you leave it out, branches alternate sides.
- Node fields:
  - `e`: emoji
  - `n`: name; must be unique among siblings
  - `t`: summary
  - `x`: detail; optional
  - `p`: properties; optional, as `{label: value}`
  - `c`: children; leave it out for a leaf

`examples/3-idiots.json` is a complete worked example with 51 nodes. Read it to see the expected tone and depth.

## Writing good nodes

- Names are labels, not sentences, written in sentence case with one emoji that fits the meaning.
- Summaries add information instead of repeating the name.
- Details explain *why it matters* or *how it connects* to the rest of the map.
- Siblings should be parallel: each one a different angle at the same level of generality.
- Stay accurate. A wrong fact on a mind map gets learned.
