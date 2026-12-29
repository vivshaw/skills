"""Check the generated style guide and render it in Chromium."""

from __future__ import annotations

import re
from typing import Any

import pytest
from build_style_guide import STYLE_GUIDE, build, token_block

VIEWPORT = 1280

INSTALL_HINT = "Install Playwright’s Chromium with `uv run playwright install chromium`."


@pytest.fixture(scope="module")
def browser() -> Any:
    """Share one isolated Chromium instance across this module."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        pytest.skip("Install Playwright with `uv sync --all-groups`.")

    with sync_playwright() as play:
        try:
            engine = play.chromium.launch(headless=True)
        except Exception as exc:
            pytest.skip(f"{INSTALL_HINT}\n  (playwright said: {exc})")
        try:
            yield engine
        finally:
            engine.close()


@pytest.fixture(scope="module")
def pages_by_theme(browser):
    """Load the style guide in a separate browser context for each theme."""
    loaded = {}
    contexts = []
    try:
        for theme in ("light", "dark"):
            context = browser.new_context(
                viewport={"width": VIEWPORT, "height": 1000},
                color_scheme=theme,
                device_scale_factor=2,
            )
            contexts.append(context)
            tab = context.new_page()
            tab.set_default_timeout(3000)
            errors: list[str] = []
            tab.on(
                "console", lambda m, sink=errors: sink.append(m.text) if m.type == "error" else None
            )
            tab.on("pageerror", lambda e, sink=errors: sink.append(str(e)))
            # `networkidle`, so the webfont has settled before anything is measured
            tab.goto(STYLE_GUIDE.resolve().as_uri(), wait_until="networkidle")
            tab.emulate_media(color_scheme=theme)
            loaded[theme] = (tab, errors)
        yield loaded
    finally:
        for context in contexts:
            context.close()


@pytest.fixture(scope="module")
def light(pages_by_theme):
    return pages_by_theme["light"]


@pytest.fixture(scope="module")
def dark(pages_by_theme):
    return pages_by_theme["dark"]


def test_style_guide_matches_generator() -> None:
    assert STYLE_GUIDE.read_text() == build(), (
        "style-guide.html differs from tools/visualizing-data/build_style_guide.py - "
        "run `uv run python tools/visualizing-data/build_style_guide.py`"
    )


def test_documented_colour_tokens_match_the_style_guide() -> None:
    palette = STYLE_GUIDE.parent.parent / "references" / "palette.md"
    declaration = re.compile(r"(--viz-[\w-]+):\s*(#[\da-f]{6});")
    reference = palette.read_text()
    examples = dict(declaration.findall(reference))
    light = dict(declaration.findall(token_block("light")))
    dark = dict(declaration.findall(token_block("dark")))
    assert examples and examples.items() <= light.items()
    assert light.keys() == dark.keys()
    for status in ("success", "warning", "danger"):
        token = f"--viz-status-{status}"
        assert f"| {status} | `{light[token]}` | `{dark[token]}` |" in reference


def test_no_console_errors(light) -> None:
    tab, errors = light
    assert errors == []


def chart_layout_errors(page):
    # Computed styles alone miss scaling applied by an SVG viewBox.
    return page.evaluate("""
        () => {
          const errors = []
          for (const svg of document.querySelectorAll(".plot svg")) {
            const bounds = svg.getBoundingClientRect()
            const boxes = []
            for (const el of svg.querySelectorAll("text, .line, .axis, .grid")) {
              const style = getComputedStyle(el)
              const text = el.localName === "text"
              const expected = text ? (el.matches(".rowlabel") ? 12 : 11)
                                    : (el.matches(".line") ? 2 : 1)
              const size = parseFloat(text ? style.fontSize : style.strokeWidth)
              const matrix = el.getScreenCTM()
              if (size * matrix.a !== expected || size * matrix.d !== expected)
                errors.push([svg.dataset.chart, el.outerHTML, "scaled"])
              if (!text) continue
              const box = el.getBoundingClientRect()
              if (box.left < bounds.left || box.right > bounds.right ||
                  box.top < bounds.top || box.bottom > bounds.bottom)
                errors.push([svg.dataset.chart, el.textContent, "clipped"])
              if (boxes.some(b => b.left < box.right && box.left < b.right &&
                                  b.top < box.bottom && box.top < b.bottom))
                errors.push([svg.dataset.chart, el.textContent, "overlap"])
              boxes.push(box)
            }
          }
          return errors
        }
    """)


def resize(page, width):
    page.set_viewport_size({"width": width, "height": 800})
    # Let ResizeObserver run between frames.
    page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")


@pytest.fixture
def responsive_page(browser):
    page = browser.new_page()
    page.set_default_timeout(3000)
    try:
        page.goto(STYLE_GUIDE.resolve().as_uri(), wait_until="networkidle")
        yield page
    finally:
        page.close()


def test_charts_reflow_without_scaling_type_or_marks(responsive_page) -> None:
    """The widest single card becomes two narrow cards at 908px."""
    page = responsive_page
    bars = page.get_by_role("group", name="Revenue mix by region")
    for width in (320, 375, 882, 907, 908, 1280):
        resize(page, width)
        assert page.evaluate("document.documentElement.scrollWidth") <= width
        errors = chart_layout_errors(page)
        assert not errors, (width, errors)
        segments = bars.locator("[data-row]").all()
        first, second = (segment.bounding_box() for segment in segments[:2])
        assert first["height"] == 24
        assert second["x"] - first["x"] - first["width"] == pytest.approx(2, abs=0.01)
        last = segments[-1].bounding_box()
        assert last["x"] + last["width"] == pytest.approx(
            bars.bounding_box()["x"] + bars.bounding_box()["width"], abs=0.5
        )


def test_narrow_charts_omit_labels_but_keep_the_selected_value(responsive_page) -> None:
    page = responsive_page
    plot = page.get_by_role("group", name="Monthly active accounts")
    bars = page.get_by_role("group", name="Revenue mix by region")
    plot.focus()
    plot.press("End")
    for width in (320, 907):
        resize(page, width)
        assert plot.get_by_role("tooltip").inner_text().startswith("Aug")
        dot = plot.locator("circle.dot").first.bounding_box()
        crosshair = plot.locator(".crosshair").bounding_box()
        assert crosshair["x"] + crosshair["width"] / 2 == pytest.approx(
            dot["x"] + dot["width"] / 2, abs=0.1
        )
        labels = bars.locator(".inlabel").count()
        segments = bars.locator("[data-row]").count()
        ticks = plot.locator(".tick").all_text_contents()
        if width == 320:
            assert 0 < labels < segments
            assert "Feb" not in ticks
        else:
            assert labels == segments
            assert "Feb" in ticks


def test_inter_actually_loaded(light) -> None:
    """A missing webfont degrades silently to a system sans - catch it here."""
    tab, _ = light
    assert tab.evaluate("document.fonts.check('16px Inter')")


def test_no_chart_card_has_a_nested_scrollbar(light) -> None:
    """A card sized to the plot but not the axis band grows its own tiny scroll."""
    tab, _ = light
    overflowing = tab.evaluate("""
        Array.from(document.querySelectorAll('.card')).filter(
            el => el.scrollHeight > el.clientHeight + 1
        ).map(el => (el.querySelector('.chart-title') || el).textContent.trim())
    """)
    assert overflowing == []


def test_every_chart_has_an_accessible_name(light) -> None:
    tab, _ = light
    unlabelled = tab.evaluate("""
        Array.from(document.querySelectorAll('svg[role="img"]'))
             .filter(s => !s.getAttribute('aria-label')).length
    """)
    assert unlabelled == 0


def test_dark_mode_is_actually_dark(dark) -> None:
    """Guards against the theme attribute overriding the OS preference again."""
    tab, _ = dark
    background = tab.evaluate("getComputedStyle(document.body).backgroundColor")
    channels = [int(v) for v in background.strip("rgba() ").split(",")[:3]]
    assert sum(channels) / 3 < 60, f"body background {background} is too light for dark mode"


def test_light_and_dark_pick_different_series_colours(light, dark) -> None:
    def first_categorical_colour(tab) -> str:
        return tab.evaluate(
            "getComputedStyle(document.documentElement).getPropertyValue('--viz-categorical-1').trim()"
        )

    assert first_categorical_colour(light[0]) != first_categorical_colour(dark[0])


@pytest.fixture(params=["light", "dark"])
def themed_page(request, pages_by_theme):
    page, errors = pages_by_theme[request.param]
    page.mouse.move(0, 0)
    yield page
    assert not errors


def test_background_series_keep_their_full_contrast(themed_page) -> None:
    chart = themed_page.get_by_role("group", name="Checkout completion rate")
    lines = chart.locator('polyline[stroke="var(--viz-background-series)"]')
    assert lines.count() > 0
    for line in lines.all():
        assert line.evaluate("""el => {
            const style = getComputedStyle(el)
            return style.opacity === "1" && style.strokeOpacity === "1"
        }""")


def test_standalone_figures_expose_values_without_controls(themed_page) -> None:
    page = themed_page
    hero = page.locator(".card:has(.hero)")
    assert "$4.2M" in hero.aria_snapshot()
    assert "Annual recurring revenue" in hero.aria_snapshot()
    meters = page.locator(".card:has(.meters)")
    expected = [
        ("Storage used", "19 GB of 50 GB (38%)"),
        ("Seats assigned", "18 of 25 (72%)"),
        ("API requests (near limit)", "94,000 of 100,000 (94%)"),
    ]
    assert meters.locator("dt").all_inner_texts() == [label for label, _ in expected]
    for meter, (label, value) in zip(meters.locator(".meter").all(), expected, strict=True):
        assert meter.locator("dd").inner_text().strip() == value
        accessible = meter.aria_snapshot()
        assert label in accessible and value in accessible

    for card in (hero, meters, *page.locator(".stat").all()):
        assert card.locator('table, details, .plot, [role="tooltip"], [tabindex]').count() == 0


def test_stat_tiles_show_all_combinations_of_delta_and_sparkline(themed_page) -> None:
    combinations = []
    for tile in themed_page.locator(".stat").all():
        delta = tile.locator(".stat-delta")
        combinations.append((delta.is_visible(), tile.locator(".spark").is_visible()))
        accessible = tile.aria_snapshot()
        assert tile.locator(".stat-label").inner_text() in accessible
        assert tile.locator(".stat-value").inner_text() in accessible
        if delta.is_visible():
            assert delta.inner_text() in accessible
    assert sorted(combinations) == [(False, False), (False, True), (True, False), (True, True)]


def test_sparklines_describe_the_trend_and_period(themed_page) -> None:
    for label, trend in [
        ("Monthly active users", "dips in March and May"),
        ("Payment failure rate", "sharpest rise in August"),
    ]:
        tile = themed_page.locator(".stat").filter(has_text=label)
        description = tile.get_by_role("img").aria_snapshot()
        assert "January to August 2026" in description
        assert trend in description


def test_each_chart_has_keyboard_access_and_a_matching_table(themed_page) -> None:
    page = themed_page
    figures = page.locator(".grid2 figure").all()
    assert figures
    for figure in figures:
        plot = figure.locator(".plot")
        plot.scroll_into_view_if_needed()
        plot.focus()
        plot.press("Home")
        tip = plot.get_by_role("tooltip")
        assert tip.is_visible()
        assert plot.evaluate("el => getComputedStyle(el).outlineStyle") != "none"
        first = tip.inner_text()
        plot.press("ArrowRight")
        assert tip.inner_text() != first
        plot.press("End")
        last = tip.inner_text()
        assert plot.get_by_role("status").text_content()
        plot.press("Escape")
        assert not tip.is_visible()

        page.keyboard.press("Tab")
        summary = figure.locator("summary")
        assert summary.evaluate("el => el === document.activeElement")
        page.keyboard.press("Enter")
        table = figure.get_by_role("table")
        assert table.is_visible()
        rows = table.locator("tbody tr")
        for reading, row, cell in [(first, rows.first, 0), (last, rows.last, -1)]:
            assert row.locator("th").inner_text() in reading
            assert row.locator("td").all()[cell].inner_text() in reading
        page.keyboard.press("Enter")
        assert not table.is_visible()


def test_line_crosshair_snaps_to_month_and_shares_tooltip(themed_page) -> None:
    plot = themed_page.get_by_role("group", name="Monthly active accounts")
    plot.scroll_into_view_if_needed()
    x, y = plot.locator("polyline").first.evaluate("""
        line => {
          const p = line.points[1].matrixTransform(line.getScreenCTM())
          return [p.x, line.getBoundingClientRect().top]
        }
    """)
    themed_page.mouse.move(x + 9, y)
    tip = plot.get_by_role("tooltip")
    assert tip.inner_text().startswith("Feb")
    assert tip.locator("strong").all_text_contents() == ["138", "104", "70"]
    assert plot.locator(".crosshair").bounding_box()["x"] == pytest.approx(x, abs=1)
    hovered = tip.inner_text()
    themed_page.mouse.move(0, 0)
    assert not tip.is_visible()
    plot.focus()
    plot.press("Home")
    plot.press("ArrowRight")
    assert tip.inner_text() == hovered
    plot.press("Tab")
    assert not tip.is_visible()


@pytest.mark.parametrize(
    ("chart", "row", "column", "expected"),
    [
        ("Revenue mix by region", 1, 3, ["North America", "12%", "Marketplace"]),
        ("New subscriptions", 2, 2, ["Q3", "231", "Actual"]),
        ("API requests per second", 3, 4, ["Thu", "600 req/s", "12:00"]),
        ("Performance against target", 0, None, ["p99 latency", "-18%"]),
    ],
)
def test_hover_selects_the_individual_mark(themed_page, chart, row, column, expected) -> None:
    plot = themed_page.get_by_role("group", name=chart)
    selector = f'[data-row="{row}"]'
    if column:
        selector += f'[data-col="{column}"]'
    plot.locator(selector).hover()
    assert plot.locator(selector + ".active").count() == 1
    assert plot.locator(".crosshair").count() == 0
    assert all(part in plot.get_by_role("tooltip").inner_text() for part in expected)


def test_scatter_uses_nearest_point_even_outside_dot(themed_page) -> None:
    plot = themed_page.get_by_role("group", name="90-day retention by cost per signup")
    plot.scroll_into_view_if_needed()
    point = plot.locator("circle").first.bounding_box()
    themed_page.mouse.move(point["x"] - 6, point["y"] + point["height"] / 2)
    assert plot.locator("circle.active").get_attribute("data-row") == "0"
    assert plot.get_by_role("tooltip").locator("strong").all_text_contents() == ["$12", "34%"]


def test_heatmap_arrow_keys_follow_rows_and_columns(themed_page) -> None:
    plot = themed_page.get_by_role("group", name="API requests per second")
    plot.focus()
    plot.press("Home")
    plot.press("ArrowRight")
    plot.press("ArrowDown")
    assert plot.get_by_role("status").text_content() == "Tue, 04:00 100 req/s"
    plot.press("ArrowUp")
    plot.press("ArrowLeft")
    assert plot.get_by_role("status").text_content() == "Mon, 00:00 0 req/s"


def test_touch_and_table_on_narrow_screen(browser) -> None:
    page = browser.new_page(viewport={"width": 320, "height": 640}, has_touch=True)
    page.set_default_timeout(3000)
    try:
        page.goto(STYLE_GUIDE.resolve().as_uri())
        plot = page.get_by_role("group", name="API requests per second")
        plot.locator('[data-row="0"][data-col="6"]').tap()
        tip = plot.get_by_role("tooltip")
        assert "20:00" in tip.inner_text()
        box = tip.bounding_box()
        assert 0 <= box["x"] <= 320 - box["width"]
        assert 0 <= box["y"] <= 640 - box["height"]
        page.locator("summary", has_text="API requests per second").tap()
        assert not tip.is_visible()
        assert page.get_by_role("table", name="API requests per second").is_visible()
        assert page.evaluate("document.documentElement.scrollWidth") <= 320

        # Tap just outside the thin column but inside its expanded touch target.
        bars = page.get_by_role("group", name="New subscriptions")
        bars.scroll_into_view_if_needed()
        bar = bars.locator("[data-row]").first.bounding_box()
        assert bar["width"] < 22
        page.touchscreen.tap(bar["x"] + bar["width"] / 2 - 11, bar["y"] + bar["height"] / 2)
        assert "180" in bars.get_by_role("tooltip").inner_text()
    finally:
        page.close()
