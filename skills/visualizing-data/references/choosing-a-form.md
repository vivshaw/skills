# Choosing a form

Decide this **before** colour. The reader's job picks the form. Often, the right form isn't a chart at all.

---

## Should this even be a chart?

| The data is... | Use | Not |
|---|---|---|
| One current value, maybe with a trend | **Stat tile** with an optional delta, sparkline, or both | A one-bar bar chart |
| A handful of headline numbers | **KPI row** of stat tiles | A grouped bar chart |
| The one number the page leads with | **Hero figure**, 48px | Anything smaller |
| One ratio against a limit | **Meter** on a same-hue track | A two-slice pie |
| More than about seven meaningful classes | **A table**, or a table beside a chart | More colours |

Do not create a chart only because this skill was invoked or the user said the word `chart` or `graph`. If the answer is one number, write the number.

---

## Choose the form and colour role

Consider what the reader is going to do with the data. Use this to determine what form and colour will best meet that need.

| What the reader has to do | Form | Colour role |
|---|---|---|
| Compare magnitudes across categories | Bars or columns | Amethyst for one series, categorical colours for several |
| Spot patterns across two dimensions, such as weekday and hour | Heatmap | Sequential colours |
| Follow a trend over time | Line, or area for a single series | Amethyst for one series, categorical colours for several |
| Tell distinct series apart | Grouped or stacked bar, multi-line | Categorical |
| Follow one series among several | Line chart with a direct label on the highlighted series | Amethyst and the background series colour |
| Judge direction against a baseline | Diverging bar, or a line against a reference | Diverging |
| See parts of a whole | Stacked bar, go horizontal when names are long | Categorical |
| Read an ordered scale (Likert, sentiment) | Diverging stacked bar, centred on neutral | Diverging |
| Compare before and after, per item | Dumbbell | One hue, two steps |

### How many series are there?

| Series | What to do |
|---|---|
| 1 | Use amethyst. The title identifies the series, so omit the legend. |
| 2–3 | Comfortable everywhere, including scatter and maps. Directly label. |
| 4–6 | Fine for stacks, bars and lines. Always provide a legend. Add direct labels when helpful. **Not** for scatter, bubble, choropleth or small multiples, which cap at three. |
| 7+ | There is no seventh colour. Fold the tail into "Other", facet into small multiples, or switch to a table. |

Never answer "too many series" by making another colour.
