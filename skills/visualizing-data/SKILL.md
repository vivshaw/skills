---
name: visualizing-data
description: Use when creating or updating a chart, graph, plot, dashboard, or other data visualization in any medium. Choose a chart type that fits the reader's task, apply the house palette and typography, and check accessibility.
---

# Visualizing data

## Overview

Start with the question the reader needs to answer. If they want to see how sales changed over the past year, use a line chart. If they only need last month's total, show the number.

Follow the house style for every chart. Use the [house palette](references/palette.md) as given unless the project requires custom colours.

Two colours that look distinct to you may be hard for a colourblind reader to tell apart. If you add or change a colour, run `scripts/validate_palette.py` once per display mode to check contrast and colour separation.

Inspect the rendered chart for layout problems the script can't detect, such as overlapping labels or clipped text.

---

## The procedure

Do these in order.

1. **Pick the form.** Read `references/choosing-a-form.md`. Ask what the reader has to *do* with the data: compare magnitudes, tell series apart, judge a direction against a baseline, or read a headline number. Use this information to choose the chart type.

2. **Write and lay out the text.** Follow the [copy guidelines](references/copy.md). Use Inter at the sizes and weights in the [typography guide](references/typography.md).

3. **Assign colour by the job it does.** Read `references/palette.md` and `references/colour.md`. Choose a data colour for identity, order, magnitude, or position relative to a baseline. Use a status colour for success, warning, or danger.

4. **Validate, if you changed anything.** Read `references/colour.md`, § Validating. Using the house palette unmodified? It is already validated, so skip ahead. Building a palette for someone else's brand, or adding a colour? Run the script and fix every FAIL before continuing:

   ```
   python3 scripts/validate_palette.py "#hex,#hex,…" --mode light --chart-background "#fbfaf9"
   ```

   Run the validation once per mode.

5. **Draw the marks to spec.** Read `references/marks.md`. Use thin bars capped at 24px, 2px lines, 8px markers, a 2px gap between adjacent fills, and 1px gridlines and axes. Place labels sparingly.

6. **Make full-sized charts interactive.** Follow [the interaction guide](references/interaction.md) for HTML and SVG charts. Show the same tooltip on hover and keyboard focus. On line and area charts, snap a vertical crosshair to the nearest x-value. Give each chart a table view.

   Meters, hero figures, and stat tiles need neither tooltips nor tables when accessible text shows every label and value. Keep [sparklines](references/marks.md#figures-when-the-form-is-a-number) static and describe the trend and time period in accessible text.

7. **Make the visualization readable without colour.** Any time you use multiple colours, also use either a legend or direct labels identifying each.

8. **Check the layout in a browser.** The validator checks only colour. Resize the chart from its narrowest to its widest layout. Keep type sizes, stroke widths and gaps constant. Look for overlapping labels, clipped text and overflow, especially where the number of columns changes.

9. **Eliminate all anti-patterns.** Read `references/anti-patterns.md` and check your chart against it. If it matches an entry, correct it.

---

## Non-negotiables

- **Amethyst is the default data colour.** Use it for a single series, a highlight, or a meter fill unless the chart calls for another colour.
- **Assign categorical colours in order.** Use each colour once. If you have a seventh series, don't add another colour. Fold it into "Other", use small multiples, or change the form of the chart.
- **Never mix two y-axes on one plot.** When you arbitrarily align two distinct scales, you invent a correlation that's not in the data. Instead, use two charts, small multiples, or index both series to a common base.
- **Keep each series colour consistent.** Filtering or sorting must preserve the colour assigned to each series.
- **Use one hue for sequential colours.** Higher values appear darker in light mode and brighter in dark mode. For diverging colours, use a warm hue below the baseline, neutral grey at the baseline, and a cool hue above it.
- **Reserve status colours for success, warning, and danger.** Pair each with an icon or label. Never use a status colour to identify a series.
- **Never use data colours for text.** Use the house text colours for labels, values, legend text, and axis ticks. In a legend, put a swatch in the series colour beside the label. A stat tile's delta can use the success or danger colour to show whether the change is good or bad.
- **Every value in a full-sized chart should be reachable without hovering.** Use a direct label, an axis, or the table view.

---

## Reference files

| File | What it covers |
|---|---|
| `references/choosing-a-form.md` | Which chart type should you use? Is a chart even right? |
| `references/palette.md` | House colours for light and dark mode, CSS tokens, and custom palettes |
| `references/colour.md` | Guidance for choosing colours, checking accessibility, and adapting when custom colours are needed. |
| `references/copy.md` | Punctuation in chart and dashboard text |
| `references/typography.md` | Inter, the type scale, numerals, and how to load the font |
| `references/marks.md` | Mark specs, spacing, labels, legends, stat tiles |
| `references/interaction.md` | Tooltips, hover, filters, loading states |
| `references/anti-patterns.md` | What goes wrong. Check every chart against this. |

## Assets

| Path | What it is |
|---|---|
| [Style guide](assets/style-guide.html) | The colour palette, type scale, and interactive charts with table views. |
| `assets/fonts/InterVariable.woff2` | Inter for the web. Also `InterVariable-Italic.woff2`. |
| `assets/fonts/InterVariable.ttf` | Inter for plotting libraries that need a font file (matplotlib, PIL, headless renderers). |
| `scripts/validate_palette.py` | The palette validator. Python 3, no dependencies. |
