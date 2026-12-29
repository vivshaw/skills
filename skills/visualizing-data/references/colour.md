# Colour

Before assigning a colour, decide what it represents.

**Data colours** represent categories, order, or values on marks. A **series colour** is the colour assigned to one series, such as amethyst for Enterprise. The same colour appears in its legend swatch. A heatmap uses data colours for its cells even when no series has a single colour.

**Status colours** signal success, warning, or danger. Use **text colours** for chart labels and values. The [house palette](palette.md#backgrounds-text-and-lines) also specifies colours for backgrounds, axes, and gridlines.

Each of the five roles below has its own rules for choosing colours from the house palette.

---

## Five colour roles

| Role | What the colour represents | How to choose it |
|---|---|---|
| **Categorical** | Identity, such as a product or region | Assign the six colours in order. Use each once. |
| **Ordinal** | Position in an order, such as a stage or tier | Use steps of one hue. Each step must be visible against the chart background. |
| **Sequential** | Magnitude, such as request volume | Use steps of one hue. The lowest step can blend into the chart background. |
| **Diverging** | Distance and direction from a baseline | Use a warm hue on one side, a cool hue on the other, and neutral grey at the baseline. |
| **Status** | Success, warning, or danger | Pair the status colour with an icon or label. |

**Would reordering the categories change the meaning?** If so, use ordinal colours. Otherwise, use categorical colours to distinguish categories.

For a single series of bars comparing unordered categories, use amethyst throughout. Bar length already shows the value.

Distinct categorical colours give each series similar visual emphasis. To highlight one series, use amethyst for that series and the background series colour for the others.

---

## Dark mode

Use the dark mode values in the house palette. They account for the darker chart background. Never invert, filter, or darken the light mode values.

---

## Second encoding channels

When a CVD distance is within in the 6–8 band, colour needs help. Any of these are adequate:

- **Direct labels** on the marks
- **A 2px gap** in the chart background colour between adjacent fills
- **Texture** such as one directional hatch at 45° and its 135° mirror

Use texture is only for accessibility, print and `forced-colors`. Never for decoration, and never on by default. Also, never horizontal or vertical, which read as gridlines. On a value scale, the hatch must be *ordered* with the value, or else it would contradict the colour.

**Draw it tone-on-tone and coarse:** a darker step of the fill's own hue, never black on colour, with enough spacing that the stripes read as separate lines rather than a shimmering field. Contrast is what makes a repeating pattern harmful. Dense, high-contrast stripes cause visual stress and are a documented trigger for pattern-sensitive epilepsy. Keeping the hatch low-contrast is what makes this channel safe to hand somebody who needs it.

---

## Validating palette correctness

> The house palette clears the target in all modes, so none of these checks are needed for a chart that uses it as documented! This only matters when updating the house palette, or adapting the method to another brand's colours.

```sh
python3 scripts/validate_palette.py "#7b36c1,#00848f,#a37300" \
    --mode light --chart-background "#fbfaf9"
```

Run this once per mode.

- **FAIL** must be fixed before shipping.
- **WARN** is legal only with its stated mitigation: a second encoding channel for a CVD distance in the 6–8 band, visible labels or a table view for sub-3:1 contrast.

The validator checks categorical colours by default. Use `--ramp` for sequential colours or `--ordinal` for ordinal colours. Both use a ramp, a series of steps in one hue. Applying the categorical checks to a ramp can flag colours that are deliberately close together.

### Categorical checks

A categorical palette is legal only if it passes all of these. Five are computed by the validator. Two are structural and are enforced by following this document.

1. **Fixed order:** *(structural)* Six hues in the documented sequence. The order determines which pairs touch, which is what makes the palette colourblind-safe. Do not change the order.
2. **Lightness band:** *(computed)* OKLCH L within the band for the mode. Outside it, a mark either burns or disappears.
3. **Chroma floor:** *(computed)* OKLCH C at or above 0.06. Below that, a hue reads as grey and loses its identity.
4. **CVD separation:** *(computed)* OKLab ΔE ×100 between colours that can touch, under simulated protanopia and deuteranopia. Target 8, floor 6. The 6–8 band is legal **only** alongside a second encoding channel.
5. **Plain-sight separation:** *(computed)* The same distance under ordinary colour vision, floor 15. **Mandatory.** A second encoding channel does not excuse it. If full-colour readers cannot tell two neighbours apart, the palette is broken.
6. **Chart background contrast:** *(computed)* At least 3:1 against the chart background, so a mark is visually distinguishable. Below that is a WARN, legal only where the values are readable another way, such as visible labels or a table view.
7. **Documented values only:** *(structural)* Every colour is a hex from `palette.md`. No eyeballed values, no near-misses.

#### Which pairs need a separation check?

By default, the validator checks adjacent colours in the categorical palette. For scatter plots, bubble charts, choropleth maps, and small multiples, any two colours could be adjacent, so use `--pairs all` to check every pair.

### Ramp checks

The validator runs four checks on sequential and ordinal colours.

1. **Monotone lightness.** Each step gets darker in light mode or brighter in dark mode. The direction must stay consistent.
2. **Step separation:** Neighbouring steps differ by at least OKLCH ΔL 0.05, so a reader can tell each band from the next.
3. **Contrast at the low end.** Compare the step closest to the chart background with that background. Below 2:1, the validator reports WARN for a sequential scale and FAIL for an ordinal scale. Every ordinal step must be visible.
4. **Hue stability:** The hue spread across the ramp stays within 45°. Wider than that, it would no longer be one hue anymore.

### Single status or text colours

For a single status colour or text colour, check WCAG text contrast. This should be 4.5:1 for normal text, and 3:1 for large. The validator's `contrast()` function may be used to check this.
