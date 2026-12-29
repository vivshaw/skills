# Marks and anatomy

A few fixed dimensions and two uses of negative space give our charts a consistent appearance. Only the data should stand out.

---

## Mark specs

| Mark | Spec |
|---|---|
| Bar / column | **At most 24px thick.** Cap it. Never let a bar fill its band. The leftover negative space lets the chart breathe. **4px rounded at the data end, square at the baseline.** All marks grow from one baseline. |
| Line | **2px**, with round joins and caps. |
| Marker, end dot | **At least 8px across** (r ≥ 4), filled with the series colour. |
| Area fill | The series colour at **~10% opacity.** |
| Gridline, axis | **1px solid line.** Use the gridline and axis colours from the [house palette](palette.md#backgrounds-text-and-lines). |

Rounding only the data end of bars is important. The rounded end says "this is where the value stops". The square end says "this is where zero is". If both ends were rounded, the bar would look like it floats away from its baseline.

Adjacent marks of the same type should all be the same width.

---

## Spacers

**Gap.** Leave a 2px gap in the chart background colour between adjacent fills, including stacked bar segments and grouped columns.

**Ring.** Draw a 2px ring in the chart background colour around each dot and end marker. The ring separates overlapping marks and counts towards the hover target.

Never draw a border around a mark to separate it from its neighbour.

---

## Labels and legends

**Two or more series need a legend or a direct identity label on each series.** Never make a reader match colours from memory. Direct end labels may replace the legend when every series can be labelled clearly without collisions, otherwise use a legend.

**If there's only one series, don't use a legend.** A box with a single swatch would uselessly repeat the title.

Direct labels must be sparing:

- **Never put a label on every point.** A number beside every dot or segment is noise and goes unread. Label the endpoint, the extreme, or the most focal series in the chart. Let the axis, the legend and the tooltip do the work.
- **Use direct labels before gridlines. Use gridlines before a second axis. Never use a second axis.**
- **Measure before placing a label inside a mark.** A label should only goes inside a bar or segment when the rendered text fits with padding on both sides. If it does not fit, move it outside the bar's end. For an interior stacked segment, which has no free end, drop it and let the legend and tooltip do the work. Never apply `overflow: hidden`. Clipping the first or last character of a label is messy and confusing.
- Bar labels are at the tip, columns on the cap, lines at the end.
- Keep axis ticks on round numbers, comma-grouped.

**Never use data colours for text.** Use the [house text colours](palette.md#backgrounds-text-and-lines) for labels, values, legend text, and axis ticks. For labels inside a filled mark, choose white or dark text to contrast with the fill. (One exception: you may use status colors for deltas in a stat tile.)

In a legend, place a swatch in the series colour beside the label. Use a dot for scatter plots, a short line for line charts, and a rectangle for bars and areas.

**When end labels collide, do not nudge them apart.** Shifting a label off its line detaches it and reads as noise. Use a thin leader line, facet into small multiples, or fall back to the legend and tooltip. Past about four converging lines, small multiples is almost always the answer.

**Series names are untrusted input.** They arrive from CSV headers, API responses and tool output. Put them into the DOM with `textContent`, never by concatenating into `innerHTML`.

---

## Figures: when the form is a number

**Stat tile.** This has four parts:

- `label` (sentence case, no trailing colon)
- `value` (600 weight, compacted: `1,284` / `12.9K` / `$4.2M`)
- `delta` (optional, signed change since a named period)
- `trend` (optional, a sparkline in the background series colour with the latest value in amethyst)

A delta can use a status colour to show whether a change is good or bad. A drop in latency and a rise in revenue can both mean success. Include the direction and comparison period in the text, such as "+12% since last week".

**Sparkline.** Show the general trend leading up to the current value. Leave out axes, labels, tooltips, and the table view. Describe the trend and time period in accessible text, such as "Monthly active users rose from January to August 2026, with dips in March and May." If readers need individual values, use a full-sized chart instead.

**Meter.** Show the current value and the limit as accessible text beside the meter, such as "19 GB of 50 GB used". Use the same hue for the fill and the track. Make the track lighter than the fill in light mode and darker in dark mode.

**Hero figure.** A single number that a page leads with. 48px, Inter, proportional figures, Include exactly one hero per view. If there are two topline numbers, don't use a hero for either.

---

## Containers

Put each full-sized chart and its [table view toggle](interaction.md#the-table-view) in the same `<figure>` or card as the title and caption.

**Any fixed height has to include the axis band.** Always use plot height plus the space the x-axis labels need. Sizing the container to the plot alone gives the card a tiny nested scrollbar, which is a common layout bug in generated charts. Better to let the container grow with its content.
