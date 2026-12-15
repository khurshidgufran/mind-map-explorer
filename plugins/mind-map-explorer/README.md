# 🗺️ Mind map explorer

A Claude skill by **Gufran Khurshid** that builds interactive, emoji-labelled mind maps for any topic: a film, a book, a science subject, a project or an event.

![Mind map of the water cycle on remote Pacific islands](https://raw.githubusercontent.com/khurshidgufran/mind-map-explorer/main/docs/screenshots/overview.png)

## What you get

- Two-sided mind map with colour-coded branches that expand and collapse
- Branch filters, Expand all, Collapse all and Reset view
- Docked details panel with properties, summary and a collapsible detailed description
- ✨ **Explore deeper**: Claude grows new child nodes on demand, as deep as you like
- 💬 **Ask Claude**: ask a question about any node and get an answer plus related nodes
- Light and dark mode, pan and zoom

Explore and Ask work when the map is published as a Claude artifact on claude.ai. The map itself works anywhere.

## Screenshots

**Details panel:** tap any node to see its properties, summary and a detailed description, ask Claude a question about it, or explore deeper.

![Details panel open on the Freshwater lens node](https://raw.githubusercontent.com/khurshidgufran/mind-map-explorer/main/docs/screenshots/details-panel.png)

**Dark mode and branch filters:** the 3 Idiots example, filtered to its Characters branch.

![3 Idiots mind map in dark mode, filtered to Characters](https://raw.githubusercontent.com/khurshidgufran/mind-map-explorer/main/docs/screenshots/dark-mode-filter.png)

## Install

### Claude (claude.ai, desktop and mobile apps)
1. Download `mind-map-explorer.zip` from the [Releases](https://github.com/khurshidgufran/mind-map-explorer/releases) page.
2. Open **Customize > Skills**, click **+**, then **Create skill > Upload a skill**.
3. Upload the ZIP and switch the skill on.

### Claude Code
```
/plugin marketplace add khurshidgufran/mind-map-explorer
/plugin install mind-map-explorer@mind-map-explorer
```

## Use

Ask Claude: *"Make a mind map of the water cycle on Pacific islands"*, or run `/mind-map-explorer <topic>`.

## Repository layout

```
.claude-plugin/marketplace.json          Claude Code marketplace catalog
plugins/mind-map-explorer/
  .claude-plugin/plugin.json             Plugin manifest
  .claude-plugin/icon.png                Plugin icon
  skills/mind-map-explorer/
    SKILL.md                             Instructions Claude follows
    references/template.md               Page template (HTML in a code block)
    references/build-script.md           Python build script (in a code block)
    examples/3-idiots.json               Worked example
```

## License

MIT © Gufran Khurshid
