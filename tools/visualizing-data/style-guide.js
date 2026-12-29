let dismissTooltip

// Each plot has one tab stop. A line selects a whole table row at a time.
// Other marks point to a row and, for grids and grouped bars, a specific cell.
function bindChart(plot) {
  const table = plot.closest("figure").querySelector("table")
  const headers = Array.from(table.tHead.rows[0].cells, cell => cell.textContent)
  const rows = table.tBodies[0].rows
  const tooltip = plot.querySelector(".tooltip")
  const status = plot.querySelector('[role="status"]')
  const svg = plot.querySelector("svg")
  const data = Array.from(rows, ({ cells }) => ({
    cells,
    name: cells[0].textContent,
    values: Array.from(cells).slice(1).map(cell => Number(cell.dataset.value)),
  }))
  let lines, marks, guide
  let selected = 0
  function layout() {
    drawChart(svg, headers, data)
    lines = Array.from(svg.querySelectorAll("polyline"))
    marks = Array.from(svg.querySelectorAll("[data-row]"))
    if (lines.length) createGuide()
    if (!tooltip.hidden) show(selected)
  }

  layout()
  const scatter = svg.dataset.chart === "scatter"
  const count = lines.length ? rows.length : marks.length
  const columns = marks[0]?.hasAttribute("data-col") ? headers.length - 1 : 1

  function createGuide() {
    guide = document.createElementNS(svg.namespaceURI, "g")
    guide.classList.add("guide")
    const rule = document.createElementNS(svg.namespaceURI, "line")
    rule.classList.add("crosshair")
    const grid = svg.querySelectorAll(".grid")
    rule.setAttribute("y1", grid[grid.length - 1].getAttribute("y1"))
    rule.setAttribute("y2", grid[0].getAttribute("y1"))
    guide.append(rule)
    for (const line of lines) {
      const dot = document.createElementNS(svg.namespaceURI, "circle")
      dot.classList.add("dot")
      dot.setAttribute("r", 5)
      dot.setAttribute("fill", line.getAttribute("stroke"))
      guide.append(dot)
    }
    guide.style.display = "none"
    svg.append(guide)
  }

  function hide() {
    if (tooltip.hidden) return
    dismissTooltip = undefined
    tooltip.hidden = true
    status.textContent = ""
    marks[selected]?.classList.remove("active")
    if (guide) guide.style.display = "none"
  }

  function show(index) {
    if (dismissTooltip !== hide) dismissTooltip?.()
    dismissTooltip = hide
    marks[selected]?.classList.remove("active")
    selected = index
    const mark = marks[index]
    const row = rows[mark ? Number(mark.dataset.row) : index]
    const column = Number(mark?.dataset.col || 0)
    const bounds = plot.getBoundingClientRect()
    let x, y
    if (guide) {
      const point = lines[0].points[index]
      const pos = point.matrixTransform(lines[0].getScreenCTM())
      x = pos.x - bounds.left
      y = bounds.height / 2
      guide.setAttribute("transform", `translate(${point.x} 0)`)
      lines.forEach((line, i) => guide.children[i + 1].setAttribute("cy", line.points[index].y))
      guide.style.display = ""
    } else {
      mark.classList.add("active")
      const rect = mark.getBoundingClientRect()
      x = rect.left - bounds.left + rect.width / 2
      y = rect.top - bounds.top + rect.height / 2
    }

    fillTooltip(row, column, mark)
    positionTooltip(bounds, x, y)
  }

  function fillTooltip(row, column, mark) {
    const label = row.cells[0].textContent
    const spoken = [label]
    tooltip.textContent = label
    for (let i = 1; i < row.cells.length; i++) {
      if (column && i !== column) continue
      const reading = document.createElement("div")
      reading.className = "reading"
      const colour = lines[i - 1]?.getAttribute("stroke") || mark?.getAttribute("fill")
      if (colour) {
        const key = document.createElement("i")
        key.style.background = colour
        reading.append(key)
      }
      const value = document.createElement("strong")
      value.textContent = row.cells[i].textContent
      reading.append(value, headers[i])
      tooltip.append(reading)
      spoken.push(headers[i] + " " + value.textContent)
    }
    if (plot.matches(":focus")) status.textContent = spoken.join(", ")
    tooltip.hidden = false
  }

  function positionTooltip(bounds, x, y) {
    const w = tooltip.offsetWidth
    const h = tooltip.offsetHeight
    const left = x + w + 14 <= bounds.width ? x + 14 : x - w - 14
    let top = y - h / 2
    if (left < 0) top = bounds.top >= h + 10 ? -h - 6 : bounds.height + 6
    tooltip.style.left = Math.max(0, left) + "px"
    tooltip.style.top = Math.max(4 - bounds.top,
      Math.min(top, window.innerHeight - bounds.top - h - 4)) + "px"
  }

  function nearest(x, y) {
    if (lines.length) {
      const line = lines[0]
      const local = new DOMPoint(x, y).matrixTransform(line.getScreenCTM().inverse())
      for (let i = 1; i < count; i++) {
        if (local.x < (line.points[i - 1].x + line.points[i].x) / 2) return i - 1
      }
      return count - 1
    }

    let best = Infinity
    let index = -1
    marks.forEach((mark, i) => {
      const box = mark.getBoundingClientRect()
      const dx = Math.abs(x - box.left - box.width / 2)
      const dy = Math.abs(y - box.top - box.height / 2)
      // Expand small targets to 24 CSS pixels. In a dense scatter plot every
      // position belongs to the closest point, even in the gaps between dots.
      if (!scatter && (dx > Math.max(12, box.width / 2 + 2) ||
                       dy > Math.max(12, box.height / 2 + 2))) return
      const distance = scatter ? Math.hypot(dx, dy)
        : Math.hypot(Math.max(0, dx - box.width / 2), Math.max(0, dy - box.height / 2))
      if (distance < best) {
        best = distance
        index = i
      }
    })
    return index
  }

  function inspect(event) {
    const index = nearest(event.clientX, event.clientY)
    if (index === -1) hide()
    else if (selected !== index || tooltip.hidden) show(index)
  }

  plot.addEventListener("pointerdown", inspect)
  plot.addEventListener("pointermove", inspect)
  plot.addEventListener("pointerleave", event => {
    if (event.pointerType !== "touch") hide()
  })
  plot.addEventListener("pointercancel", hide)
  plot.addEventListener("focus", () => {
    if (plot.matches(":focus-visible")) show(selected)
  })
  plot.addEventListener("blur", hide)
  plot.addEventListener("keydown", event => {
    const next = {
      ArrowLeft: selected - 1, ArrowRight: selected + 1,
      ArrowUp: selected - columns, ArrowDown: selected + columns,
      Home: 0, End: count - 1,
    }[event.key]
    if (next === undefined) return
    event.preventDefault()
    show(Math.max(0, Math.min(count - 1, next)))
  })
  let width = svg.clientWidth
  new ResizeObserver(() => {
    if (svg.clientWidth && svg.clientWidth !== width) {
      width = svg.clientWidth
      layout()
    }
  }).observe(plot)
  if (svg.dataset.chart === "stacked") document.fonts.ready.then(layout)
}

document.querySelectorAll(".plot").forEach(bindChart)
document.addEventListener("keydown", event => {
  if (event.key === "Escape") dismissTooltip?.()
})
document.addEventListener("pointerdown", event => {
  if (!event.target.closest(".plot")) dismissTooltip?.()
})
