// No viewBox. Each SVG unit is one CSS pixel, even when the card changes width.
function drawChart(svg, headers, rows) {
  const width = svg.clientWidth
  const chart = svg.dataset.chart
  const left = chart === "scatter" || chart === "emphasis" ? 44 : 36
  const bottom = 208.5
  const right = width - (chart === "line" ? 84 : 18)
  const span = right - left
  svg.replaceChildren()

  function add(tag, attributes) {
    const node = document.createElementNS(svg.namespaceURI, tag)
    for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value)
    svg.append(node)
    return node
  }

  function label(kind, text, x, y, anchor = "middle") {
    const node = add("text", { class: kind, x, y, "text-anchor": anchor })
    node.textContent = text
    return node
  }

  function grid(max, step, suffix = "") {
    const y = value => bottom - 192 * value / max
    for (let tick = 0; tick <= max; tick += step) {
      add("line", { class: "grid", x1: left, x2: right, y1: y(tick), y2: y(tick) })
      label("tick", tick + suffix, left - 8, y(tick) + 4, "end")
    }
    return y
  }

  function trend(x, y, column, stroke) {
    const points = rows.map(({ values }, i) => `${x(i)},${y(values[column])}`).join(" ")
    add("polyline", { class: "line", points, stroke })
  }

  function lines() {
    const emphasis = chart === "emphasis"
    const y = emphasis ? grid(100, 50, "%") : grid(300, 100)
    const last = rows.length - 1
    const x = i => left + i * span / last
    // Keep the first and last months even when only a few ticks fit.
    const minSpacing = 36
    const stride = Math.max(1, Math.ceil(minSpacing * last / span))
    for (let i = 0; i < last && right - x(i) >= minSpacing; i += stride) {
      label("tick", rows[i].name, x(i), bottom + 19)
    }
    label("tick", rows[last].name, right, bottom + 19)
    headers.slice(1).forEach((name, i) => {
      if (emphasis && i > 0) {
        trend(x, y, i, "var(--viz-background-series)")
        return
      }
      const fill = `var(--viz-categorical-${i + 1})`
      trend(x, y, i, fill)
      const cy = y(rows[last].values[i])
      add("circle", { class: "dot", cx: right, cy, r: 4, fill })
      if (emphasis) {
        const value = rows[last].cells[i + 1].textContent
        label("datalabel", `${name} (${value})`, right - 8, cy - 12, "end")
      } else {
        label("rowlabel", name, right + 12, cy + 4, "start")
      }
    })
  }

  // Draw from the baseline towards the right. Rotate for columns or mirror
  // for negative values so only the data end has rounded corners.
  function bar(x, y, length, thickness, attributes, transform = "") {
    const r = Math.min(4, length, thickness / 2)
    const d = `M0 0 H${length - r} q${r} 0 ${r} ${r} v${thickness - 2 * r}
      q0 ${r} ${-r} ${r} H0 Z`
    add("path", { d, transform: `translate(${x} ${y}) ${transform}`, ...attributes })
  }

  function stacked() {
    const start = 104
    const labels = []
    rows.forEach(({ name, values, cells }, row) => {
      const y = 24 + row * 56
      label("rowlabel", name, start - 12, y + 16, "end")
      let x = start
      values.forEach((value, i) => {
        const last = i === values.length - 1
        const key = last ? "background-series" : `categorical-${i + 1}`
        const attributes = { "data-row": row, "data-col": i + 1, fill: `var(--viz-${key})` }
        const share = value / 100 * (width - start)
        const w = share - (last ? 0 : 2)
        if (last) bar(x, y, w, 24, attributes)
        else add("rect", { x, y, width: w, height: 24, ...attributes })
        const text = label("inlabel", cells[i + 1].textContent, x + w / 2, y + 16)
        text.setAttribute("fill", last ? "var(--viz-text-on-background-series)"
          : "var(--viz-text-on-categorical)")
        labels.push({ text, w })
        x += share
      })
    })
    const crowded = labels.filter(({ text, w }) => text.getComputedTextLength() + 12 > w)
    for (const { text } of crowded) text.remove()
  }

  function grouped() {
    const y = grid(300, 100)
    const band = span / rows.length
    const w = Math.min(24, (band - 24) / 2)
    rows.forEach(({ name, values }, row) => {
      const centre = left + (row + 0.5) * band
      values.forEach((value, i) => {
        const x = centre - w - 1 + i * (w + 2)
        bar(x, bottom, bottom - y(value), w,
          { "data-row": row, "data-col": i + 1, fill: `var(--viz-categorical-${i + 1})` }, "rotate(-90)")
      })
      label("tick", name, centre, bottom + 19)
    })
    add("line", { class: "axis", x1: left, x2: right, y1: bottom, y2: bottom })
  }

  function heatmap() {
    const start = 42
    const step = (width - start + 2) / (headers.length - 1)
    rows.forEach(({ name, values }, row) => {
      const y = 20 + row * 38
      label("rowlabel", name, start - 12, y + 22, "end")
      values.forEach((value, i) => {
        add("rect", { "data-row": row, "data-col": i + 1, x: start + i * step, y,
          width: step - 2, height: 36, rx: 2, fill: `var(--viz-sequential-amethyst-${value + 100})` })
      })
    })
    headers.slice(1).forEach((hour, i) => {
      label("tick", step < 42 ? hour.slice(0, 2) : hour, start + (i + 0.5) * step - 1, bottom + 19)
    })
  }

  function diverging() {
    const mid = Math.floor((width + 84) / 2) + 0.5
    const scale = (width - mid - 38) / 25
    rows.forEach(({ name, values: [value], cells }, row) => {
      const y = 19 + row * 36
      label("rowlabel", name, 76, y + 15, "end")
      const direction = Math.sign(value)
      const length = Math.abs(value) * scale
      const shade = 4 + direction * Math.min(4, 1 + Math.floor(Math.abs(value) / 25 * 4))
      bar(mid, y, length, 22, { "data-row": row, fill: `var(--viz-diverging-${shade})` },
        `scale(${direction} 1)`)
      label("datalabel", cells[1].textContent, mid + direction * (length + 8), y + 15,
        value < 0 ? "end" : "start")
    })
    add("line", { class: "axis", x1: mid, x2: mid, y1: 15, y2: 225 })
  }

  function scatter() {
    const y = grid(100, 25, "%")
    const x = value => left + value / 100 * span
    const channels = [...new Set(rows.map(row => row.name))]
    rows.forEach(({ name, values: [cost, retention] }, row) => {
      add("circle", { "data-row": row, cx: x(cost), cy: y(retention), r: 5,
        fill: `var(--viz-categorical-${channels.indexOf(name) + 1})`, class: "dot" })
    })
    for (let i = 0; i <= 100; i += 25) label("tick", "$" + i, x(i), bottom + 19)
  }

  const render = { line: lines, emphasis: lines, stacked, grouped, heatmap, diverging, scatter }
  render[chart]()
}
