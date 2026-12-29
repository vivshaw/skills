# Interaction

Make full-sized HTML and SVG charts interactive.

Meters, hero figures, and stat tiles need neither tooltips nor tables when accessible text gives every label and value. For example, "19 GB of 50 GB used" tells readers both the current value and the limit.

Keep [sparklines](marks.md#figures-when-the-form-is-a-number) static. Describe the trend and time period in accessible text. Leave the sparkline out of the tab order.

---

## Tooltips and hover

**Tooltips should enhance, never gate.** Every value a tooltip shows must be reachable without a pointer, through a direct label, an axis, or the table view. Keyboard focus should show exactly what hover shows.
- **On line and area charts, tracks the X with a crosshair.** Use a vertical hairline to track the pointer. Snap it to the nearest data position. Readers aim at a date, not at a 2px line.
- **On bars and cells, the mark is the target.** Don't use a crosshair. Each bar, segment, dot or heat cell should have its own tooltip. The hovered mark should visibly respond with a slight lift or lightening.
- **Lists every series at the hovered X in a single tooltip.** The pointer should never have to land on a particular line to get its number.
- **The value leads, the label follows.** In a tooltip the number is the strong, high-contrast element and the series name is secondary. This is the inverse of a legend, because here the reader already knows which series they are asking about.
- **Key series with a short stroke, not a filled box.** At tooltip density, a solid swatch is heavy colour doing a label's job. Legends should still mirror the mark: a rect for bars and areas, a line for lines, a dot for scatter.
- **The hit target must be large enough for accessibility.** It should be at least 24px. It's OK for the target to be larger than the visual mark, as an 8px scatter dot is an inaccessibly small pinpoint. For dense scatter, use a nearest-point layer so the pointer only has to be *closest*.
- **A value that can't fit on its mark should live in the tooltip.** It should also be represented in the table view, so it's never gated behind a hover.

---

## Filters and time ranges

Use standard HTML form controls for filters. Match the chart's text, background, and border colours.

- **Place in a single row, above everything they apply.** Never place them inside a chart card. Never use a separate filter per chart. If one chart needs its own range, it belongs on a different page.
- **Place date ranges first.** This is the most common control readers would reach for. Offer context-relevant presets: today, last 7 / 30 / 90 days, month to date. Put them before a custom range. Nobody wants to fight a calendar grid to say "last 30 days".
- **Filters should filter everything below them.** Every chart, stat and table should re-render against the same slice and the numbers should always agree.
- **While refetching, keep the frame.** While data reloads, charts should continue to show their previous render at reduced opacity. No skeletons, layout jump, or flashes of content.

---

## The table view

Give every full-sized chart a table view. Build the `<table>` from the same data as the plot so the values always agree. Add a toggle to the figure so readers can open the table.

Check a data point on your chart with both the pointer and the keyboard. Confirm that both tooltip readings match the table.
