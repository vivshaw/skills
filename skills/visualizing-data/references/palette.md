# The house palette

The palette is composed of jewel tones: deep, saturated, and rich.

Amethyst is the default data colour. Use it for a single series, a highlighted mark, a meter fill, or the latest value on a sparkline.

Use the exact values for each mode. Both modes use the same six categorical hues, with different lightness levels for each chart background. Never invert or filter the light mode values.

---

## Categorical colours: identity

Assign categorical colours in the order shown. Use each colour once.

| Order | Name | Light | Dark | Description |
|---|---|---|---|---|
| 1 | **amethyst** | `#7b36c1` | `#aa6cf6` | deep violet (default) |
| 2 | **tourmaline** | `#00848f` | `#0bb6c5` | deep teal |
| 3 | **topaz** | `#a37300` | `#d89b07` | amber gold |
| 4 | **rubellite** | `#ae1387` | `#e851b9` | magenta |
| 5 | **sapphire** | `#0462d3` | `#5097ff` | true blue |
| 6 | **emerald** | `#008455` | `#23ba7d` | deep green |

The categorical palette excludes red because readers may interpret red and green as failure and success. Use [status colours](#status-colours-state) to signal those states.

### Accessibility checks

Here are the smallest colour separations between adjacent colours in the palette and the lowest contrast against the chart background:

| | Light | Dark |
|---|---|---|
| Worst adjacent pair, simulated protanopia/deuteranopia | ΔE **14.1** | ΔE **12.5** |
| Worst adjacent pair, ordinary colour vision | ΔE **19.6** | ΔE **24.1** |
| Lowest contrast against the chart background | **4.02:1** (topaz) | **5.45:1** (amethyst) |

All six categorical colours exceed 3:1 contrast against the chart background in both modes. The validator measures colour separation as OKLab distance multiplied by 100 (ΔE). The target under simulated colour blindness is 8, with a minimum of 6.

### When any pair of colours can appear together

In scatter plots, bubble charts, choropleth maps, and small multiples, any two colours can appear side by side. Even colours at opposite ends of the palette must be easy to distinguish.

**Use only the first three categorical colours.** Every pair meets the separation targets in both modes. No set of four categorical colours meets those targets in both modes.

| First three colours, all pairs | Light | Dark |
|---|---|---|
| Simulated protanopia/deuteranopia | ΔE 14.2 | ΔE 12.5 |
| Ordinary colour vision | ΔE 19.6 | ΔE 24.1 |

For more than three categories, group them or split the chart into separate panels.

### More than six series

Group less important series into "Other" and use the background series colour for that group. You can also split the chart into small multiples or choose another chart type.

---

## Sequential colours: magnitude

Use one hue per scale. Start with amethyst. Step 600 in light mode and step 500 in dark mode match the first categorical colour.

**Amethyst, light mode.** Higher values appear darker.

| 100 | 200 | 300 | 400 | 500 | 600 | 700 |
|---|---|---|---|---|---|---|
| `#f2eaff` | `#e0cdfe` | `#c2a2f3` | `#af7fef` | `#9654e0` | `#7b36c1` | `#5a2391` |

**Amethyst, dark mode.** Higher values appear brighter.

| 100 | 200 | 300 | 400 | 500 | 600 | 700 |
|---|---|---|---|---|---|---|
| `#362151` | `#5c3589` | `#713bad` | `#904ed9` | `#aa6cf6` | `#c095fd` | `#d8c1fe` |

If a view needs two independent sequential scales, use **tourmaline** for the second.

| mode | 100 | 200 | 300 | 400 | 500 | 600 | 700 |
|---|---|---|---|---|---|---|---|
| light | `#e6f1f2` | `#afe2e8` | `#63c9d4` | `#32b1be` | `#079ba8` | `#00848f` | `#1f666d` |
| dark | `#223739` | `#26555a` | `#20737b` | `#0d94a0` | `#0bb6c5` | `#36d1e0` | `#8ee5ef` |

Use at most two sequential scales in one view.

### Sequential versus ordinal

For continuous values in heatmaps and choropleth maps, use the full sequential scale. The lowest step can blend into the chart background because it represents values near zero.

For ordinal colours, use a shorter range of the same scale. Every stage, tier, or age band must stand out against the chart background.

| ramp | light starts at | dark starts at |
|---|---|---|
| amethyst | step **300** (2.06:1) | step **200** (2.05:1) |
| tourmaline | step **400** (2.47:1) | step **200** (2.23:1) |

---

## Diverging colours: polarity

Use topaz below the baseline, neutral grey at the baseline, and sapphire above it. The scale has four steps on each side with matching lightness.

**Light mode** uses the darkest colours at the extremes. The midpoint nearly matches the chart background.

`#6c4c04`, `#936907`, `#b88930`, `#d9b06a`, **`#e8e7eb`**, `#9cb9e4`, `#5191f0`, `#076be3`, `#034da8`

**Dark mode** uses the brightest colours at the extremes. The midpoint recedes.

`#d4aa61`, `#b1832a`, `#8c6307`, `#654703`, **`#2e2d31`**, `#03489e`, `#0665d8`, `#438af2`, `#91b3e5`

The two classes either side of the light-mode midpoint sit just under 2:1 (1.94 and 1.92). That is correct, as they mean "barely off the baseline". But it makes a scale legend mandatory, and those classes must never be the only place a value appears.

Never put a hue at the midpoint, and never use two cool hues as the two poles. Amethyst and sapphire would fail this: both cool, so neither end reads as the opposite of the other.

---

## Status colours: state

Reserve status colours for success, warning, and danger. Use them for indicators such as badges, arrows, threshold lines, and changes in a stat tile. Pair each with an icon or label.

| Role | Light | Dark | Light contrast | Dark contrast |
|---|---|---|---|---|
| success | `#128537` | `#2dbe56` | 4.54:1 | 7.59:1 |
| warning | `#be7c06` | `#f5a41e` | 3.32:1 | 8.99:1 |
| danger | `#ce1c20` | `#f6584e` | 5.29:1 | 5.66:1 |

### Status colours and categorical colours

Success can look like emerald, and warning can look like topaz. The table shows the colour separation (ΔE) for each pair.

| Pair | Light ΔE | Dark ΔE |
|---|---|---|
| success ↔ emerald | 3.8 | 5.1 |
| warning ↔ topaz | 5.5 | 5.6 |
| danger ↔ rubellite | 16.5 | 15.8 |

---

## Backgrounds, text, and lines

| Role | Light | Dark | Used for |
|---|---|---|---|
| Chart background | `#fbfaf9` | `#141317` | Plot background, gaps, and rings |
| Page background | `#f7f6f9` | `#09080b` | Page behind the cards |
| Primary text | `#1c191f` | `#f4f3f6` | Titles, values, and hero figures |
| Secondary text | `#59575d` | `#b2b0b5` | Subtitles, legend text, and captions |
| Muted text | `#747378` | `#86838a` | Axis tick labels and footnotes |
| Gridline | `#e3e2e6` | `#262429` | Solid 1px gridlines |
| Axis | `#bebdc1` | `#434147` | Axes and baselines |
| Background series | `#8d8b8f` | `#706d74` | Series behind a highlight and the "Other" category |
| Border | `rgba(28,25,31,0.10)` | `rgba(244,243,246,0.10)` | Card edges |

In both modes, muted text has at least 4.5:1 contrast against the chart background. Background series have at least 3:1.

---

## CSS tokens

Use the colour values in this reference. The [style guide](../assets/style-guide.html) shows how they look in charts.

| Role | Token names |
|---|---|
| Categorical | `--viz-categorical-1` through `--viz-categorical-6`, in palette order |
| Sequential and ordinal | `--viz-sequential-amethyst-100` through `--viz-sequential-amethyst-700`, in steps of 100. Replace `amethyst` with `tourmaline` for the second scale. |
| Diverging | `--viz-diverging-0` through `--viz-diverging-8`, in palette order. Step 4 is the neutral midpoint. |
| Status | `--viz-status-success`, `--viz-status-warning`, and `--viz-status-danger` |

Use these colours for labels inside filled marks and for the unfilled part of a meter in a warning state.

| Token | Light | Dark |
|---|---|---|
| `--viz-text-on-categorical` | `#ffffff` | `#141317` |
| `--viz-text-on-background-series` | `#1c191f` | `#ffffff` |
| `--viz-status-warning-track` | `#fee1bf` | `#50391b` |

The following CSS shows the light mode values for backgrounds, text, lines, and categorical colours.

```css
.viz {
  color-scheme: light;
  --viz-chart-background:  #fbfaf9;
  --viz-page-background:   #f7f6f9;
  --viz-text-primary:      #1c191f;
  --viz-text-secondary:    #59575d;
  --viz-text-muted:        #747378;
  --viz-gridline:          #e3e2e6;
  --viz-axis:              #bebdc1;
  --viz-background-series: #8d8b8f;
  --viz-categorical-1: #7b36c1; /* amethyst */
  --viz-categorical-2: #00848f; /* tourmaline */
  --viz-categorical-3: #a37300; /* topaz */
  --viz-categorical-4: #ae1387; /* rubellite */
  --viz-categorical-5: #0462d3; /* sapphire */
  --viz-categorical-6: #008455; /* emerald */
}

@media (prefers-color-scheme: dark) {
  :root:where(:not([data-theme="light"])) .viz { /* …dark values… */ }
}
:root[data-theme="dark"] .viz { /* …the same dark values… */ }
```

Define dark mode values in both selectors. The media query follows the operating system setting. An explicit theme selection takes precedence.

---

## Adapting this to somebody else's brand

Even if the palette is not used, the method should be. Given a different set of ramps:

1. For each categorical colour, take the step whose OKLCH lightness sits in the mode's band and whose chroma clears the floor.
2. Run the validator on **candidate orderings**, not just one. The order determines which pairs the validator checks by default.
3. Keep only orderings that clear every gate in both modes, then choose among those on looks.
4. For any adjacent pair under the target, hold its hue constant and move one colour a step lighter or darker. Re-run.

This is how the palette above was developed.
