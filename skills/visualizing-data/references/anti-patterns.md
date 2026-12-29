# Anti-patterns

Check every chart against this list before calling it done. If the output matches an entry, it is wrong and must be fixed.

---

## Colour and encoding

| Avoid | Instead |
|---|---|
| Plotting two series on the same chart against separate y-axes. | Use separate charts. Adjusting either scale can make unrelated trends appear to match. To compare relative changes, index both series to 100 at the same starting date. |
| Reassigning colours when a filter hides a series. | Keep each series colour consistent. If Acme is amethyst before filtering, it should stay amethyst afterwards. |
| Adding a seventh categorical colour or reusing the first. | Group less important categories into "Other", split the chart into small multiples, or use a table. |
| Judging by eye whether colourblind readers can tell colours apart. | For each new or modified palette, [run the validator](colour.md#validating-palette-correctness) once per display mode. |
| Making taller bars darker when comparing unordered categories. | For a single series, use amethyst for every bar. Bar length already shows the value. |
| Using multiple hues on a single sequential scale. | Use the [sequential palette](palette.md#sequential-colours-magnitude). Use amethyst for the first scale and tourmaline for a second. Higher values appear darker in light mode and brighter in dark mode. |
| Using two cool hues or a coloured midpoint on a diverging scale. | Use the [diverging palette](palette.md#diverging-colours-polarity). Use topaz below the baseline, neutral grey at the baseline, and sapphire above it. |
| Using status colours to identify series or categorical colours to signal status. | Use categorical colours to identify series. Pair each [status colour](palette.md#status-colours-state) with an icon or label. For example, if the error rate exceeds a threshold, keep the line's colour and add a warning icon beside it. |
| Using red and green to distinguish categories such as sales regions. | Use the [house categorical palette](palette.md#categorical-colours-identity). Readers may interpret red and green as failure and success. |

---

## Form

| Avoid | Instead |
|---|---|
| Giving every series a distinct colour when readers need to follow just one series. | Highlight that series in amethyst and label it directly. Use the background series colour for the others. |
| Drawing a single bar to show one value. | Show the number and its label in a [stat tile](marks.md#figures-when-the-form-is-a-number). |
| Using a two-slice pie chart to show how much of a limit you've used. | Use a meter. Label it with the value and the limit, such as "32 GB of 50 GB used". |
| Asking readers to compare nearly equal slices of a pie or donut chart. | Use bars with a common baseline or show the values side by side. |
| Relying on colour alone to distinguish more than about seven value ranges. | Use a table. If the chart also shows a useful pattern, put the table beside it. |

---

## Marks, labels, and layout

| Avoid | Instead |
|---|---|
| Drawing bars so thick that they touch. | Cap [bar thickness](marks.md#mark-specs) at 24px and leave space between bars. |
| Filling large areas with saturated colour. | Use the series colour at about 10% opacity for area fills. Reserve saturated colours for small marks and accents. |
| Drawing heavy or dashed gridlines and axes. | Use solid 1px lines in the gridline and axis colours from the house palette. Readers may mistake a dashed line for a projection or threshold. |
| Labelling every data point with its value. | Label only endpoints, extremes, or values in the series you want to highlight. For multiple series, identify each one with a [direct label or legend](marks.md#labels-and-legends). |
| Outlining marks to separate them. | Leave a 2px gap between adjacent fills and draw a 2px ring around each marker. Use the chart background colour for both. |
| Clipping a label inside a bar with `overflow: hidden`. | Measure the label with padding on both sides. If it won't fit, move it outside the bar. For an interior segment of a stacked bar, show the value in the tooltip and table instead. |
| Sizing a chart card to the plot alone. | Let the card grow with its contents. If the height is fixed, include space for the x-axis labels to prevent a nested scrollbar. |
| Switching to a display or serif font for the page's headline number. | Set the [hero figure](typography.md#the-scale) in Inter at 48px. |
| Using `tabular-nums` for a large standalone number. | Use [proportional digits](typography.md#working-with-numerals) for hero figures and stat tiles. Reserve `tabular-nums` for numbers that need to line up vertically. |
| Inverting the light palette for dark mode. | Use the dark mode values in the [house palette](palette.md). |
| Adding texture by default or for decoration. | Use [hatching](colour.md#second-encoding-channels) only for print, `forced-colors`, or when a reader enables it for accessibility. |
| Using dense, high-contrast stripes. | Space lines widely and draw them at 45° or 135° in a darker shade of the fill colour. On a value scale, vary the pattern in the same order as the values. |

---

## Interaction and accessibility

| Avoid | Instead |
|---|---|
| Requiring readers to hover to see a value. | Show the same [tooltip](interaction.md#tooltips-and-hover) on keyboard focus. Make every value available through a label, an axis, or the table view. |
| Requiring the pointer to land exactly on a small mark. | Give each mark a target of at least 24px. In dense scatter plots, show the tooltip for the point nearest the pointer. |
| Giving each chart its own filters or placing filters inside a chart card. | Put [one row of filters](interaction.md#filters-and-time-ranges) above all the charts, figures, and tables they control. |
| Replacing a chart with a loading placeholder every time the data refreshes. | Keep the previous chart in place at reduced opacity until the new data arrives. |
| Asking readers to estimate a value from colour alone. | For a continuous scale, show exact values in labels or in the table view. |
| Omitting the table view for a full-sized chart. | Build the [table view](interaction.md#the-table-view) from the chart data. |
| Asking readers to look up individual values on a [sparkline](marks.md#figures-when-the-form-is-a-number). | Use a full-sized chart for that task. Keep sparklines static and describe the trend and time period in accessible text. |
| Inserting series names with `innerHTML`. | Use `textContent` so the browser treats names from CSV headers and API responses as plain text. |
