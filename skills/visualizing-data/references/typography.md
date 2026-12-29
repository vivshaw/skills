# Typography

**The brand typeface is Inter**, everywhere. Inter is a neutral grotesque with unusually good numerals and a large x-height, which are perfect properties for charts. Inter stays legible as small as 11px on an axis, and holds up at 48px on a hero figure, without looking like two different fonts. It also includes OpenType features that can fix some specific ways numbers go wrong, such as tabular figures, a slashed zero, and a tailed lowercase `l`.

The font ships alongside this skill in several formats:

| File | For |
|---|---|
| `assets/fonts/InterVariable.woff2` | web |
| `assets/fonts/InterVariable-Italic.woff2` | web italics, if needed |
| `assets/fonts/InterVariable.ttf` | matplotlib, PIL, headless renderers, anything that wants a ttf font file |

---

## The scale

Use the sizes below in CSS pixels. When the container changes width, recalculate the positions of marks and labels. Scaling the whole SVG also scales the type. If space runs short, show fewer ticks and omit values that no longer fit inside their marks. Keep those values available in the tooltip and table.

| Role | Size / line-height | Weight | Tracking | Text colour |
|---|---|---|---|---|
| Hero figure | 48 / 1.0 | 600 | −0.02em | primary |
| Stat-tile value | 30 / 1.1 | 600 | −0.015em | primary |
| Section heading | 20 / 1.3 | 600 | −0.01em | primary |
| Chart title | 16 / 1.4 | 600 | −0.005em | primary |
| Subtitle, caption | 13 / 1.45 | 400 | 0 | secondary |
| Legend, series label | 12 / 1.3 | 500 | 0 | secondary |
| Data label on a mark | 11 / 1.2 | 600 | 0 | primary |
| Axis tick | 11 / 1.2 | 400 | 0 | muted |
| Table cell | 12 / 1.5 | 400 | 0 | secondary |
| Footnote, source | 11 / 1.45 | 400 | 0 | muted |

The system has two core weights. Use **400** for anything the reader can scan past, and **600** for anything they are meant to stop on. 500 appears exactly once, on legend labels, where 400 would disappears next to a swatch but 600 would compete with the title.

---

## Working with Numerals

- **Columns of numbers must use `tabular-nums`.** Table cells, axis ticks, tooltip values, and anything else that stacks vertically and has to line up.
- **Large standalone numbers must not use `tabular-nums`.** Tabular figures give every digit the width of a zero, which makes `121` look gappy at 48px. Hero figures and stat tile values should use the default proportional figures.
- **Add `slashed-zero` wherever a zero could be read as an O:** identifiers, codes, and dense tables.
- **Use compact numbers where space is limited.** For example, write `12.9K` or `$4.2M`. For full-sized charts, show the exact values in the tooltip and table. If readers need an exact standalone value, display it directly.

```css
.viz-table td, .viz-axis text { font-variant-numeric: tabular-nums slashed-zero; }
.viz-hero, .viz-stat-value  { font-variant-numeric: proportional-nums; }
```

Optionally add `font-feature-settings: "cv05" 1` to distinguish lowercase `l` from `1` in dense labels. It is a real improvement in tables of identifiers, but unnecessary anywhere else.

---

## Loading it

Self-host from the bundled file. One `@font-face` covers every weight.

```css
@font-face {
  font-family: "Inter";
  src: url("./fonts/InterVariable.woff2") format("woff2");
  font-weight: 100 900;
  font-style: normal;
  font-display: swap;
}

.viz {
  font-family: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
  font-synthesis-weight: none;
}
```

The fallback stack ensures that if the file cannot load, the chart falls back to a system grotesque with similar metrics. font-synthesis-weight: none prevents the browser from artificially thickening letters if the fallback font lacks a bold weight.

For plotting libraries, point them at the `.ttf`:

```python
from matplotlib import font_manager
font_manager.fontManager.addfont("assets/fonts/InterVariable.ttf")
plt.rcParams["font.family"] = "Inter"
```

---

## In an artifact or a sandbox

Where the bundled file cannot be reached, load Inter from Google Fonts instead, keep the same fallback stack, and change nothing else. The scale, weights and numeral rules are all independent of how the font arrives.
