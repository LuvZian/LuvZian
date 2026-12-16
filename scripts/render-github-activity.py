"""Render the profile's public GitHub contribution calendar as local SVGs."""

import argparse
import re
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

CALENDAR_URL = "https://github.com/users/LuvZian/contributions"
PALETTES = {
    "dark": {
        "paper": "#101715",
        "border": "#426D60",
        "text": "#DEEAE3",
        "muted": "#B2C8BD",
        "accent": "#91CDB4",
        "levels": ("#1D2D26", "#365348", "#548676", "#72A891", "#91CDB4"),
    },
    "light": {
        "paper": "#F8F8F1",
        "border": "#ABBFB1",
        "text": "#20352B",
        "muted": "#4E6558",
        "accent": "#34634F",
        "levels": ("#E4EEE5", "#BDD8C6", "#87B69C", "#558C73", "#2C654E"),
    },
}
WEEKS = 26
ASSETS = Path(__file__).resolve().parents[1] / "assets" / "workspace"


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cells = {}
        self.counts = {}
        self.tooltip = None

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "td" and {"data-date", "data-level", "id"} <= attrs.keys():
            day = date.fromisoformat(attrs["data-date"])
            level = int(attrs["data-level"])
            if not 0 <= level <= 4:
                raise ValueError(f"Unexpected contribution level: {level}")
            self.cells[day] = (attrs["id"], level)
        elif tag == "tool-tip" and "for" in attrs:
            self.tooltip = attrs["for"]

    def handle_data(self, text):
        if self.tooltip:
            match = re.match(r"(No|[\d,]+) contributions? on ", text.strip())
            if match:
                value = match[1]
                self.counts[self.tooltip] = 0 if value == "No" else int(value.replace(",", ""))

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.tooltip = None


def read_calendar(html, current_date=None):
    calendar = Calendar()
    calendar.feed(html)
    if not calendar.cells:
        raise ValueError("No public contribution dates were found")
    end = max(calendar.cells)
    if current_date and abs((current_date - end).days) > 3:
        raise ValueError(f"The newest contribution date, {end}, is outside the refresh window")
    start = end - timedelta(days=(end.weekday() + 1) % 7, weeks=WEEKS - 1)
    days = []
    for offset in range((end - start).days + 1):
        day = start + timedelta(days=offset)
        cell_id, level = calendar.cells[day]
        days.append((day, level, calendar.counts[cell_id]))
    return start, end, days


def render_svg(start, end, days, width, palette):
    inset = 26 if width < 700 else 42
    grid_width = width - inset * 2
    height = 218
    total = sum(count for _, _, count in days)
    active = sum(count > 0 for _, _, count in days)
    period = f"{start.isoformat()} — {end.isoformat()}"
    chart = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">',
        '<title id="title">Public GitHub contributions</title>',
        f'<desc id="description">{period}. {total:,} contributions across {active} active days.</desc>',
        f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="13" fill="{palette["paper"]}" stroke="{palette["border"]}"/>',
        f'<text x="{inset}" y="39" fill="{palette["text"]}" font-family="Georgia, serif" font-size="24">Contribution Graph</text>',
        f'<g font-family="monospace" fill="{palette["muted"]}" font-size="13">',
        f'<text x="{inset}" y="63">{period}</text>',
        f'<text x="{width - inset}" y="39" text-anchor="end" fill="{palette["accent"]}">{total:,} contributions</text>',
    ]
    step = grid_width / WEEKS
    for index in range(WEEKS):
        month_start = start + timedelta(weeks=index)
        if index == 0 or (index > 1 and (month_start - timedelta(weeks=1)).month != month_start.month):
            chart.append(f'<text x="{inset + index * step:.2f}" y="87">{month_start:%b}</text>')
    chart.append("</g>")
    for index, (day, level, count) in enumerate(days):
        week, weekday = divmod(index, 7)
        x = inset + week * step
        y = 99 + weekday * 13
        chart.append(
            f'<rect x="{x:.2f}" y="{y}" width="{step - 4:.2f}" height="10" rx="2" fill="{palette["levels"][level]}">'
            f'<title>{day.isoformat()} · {count} contributions</title></rect>'
        )
    chart.append(f'<g font-family="monospace" fill="{palette["muted"]}" font-size="11"><text x="{width - inset - 126}" y="207">Less</text>')
    for index, color in enumerate(palette["levels"]):
        chart.append(f'<rect x="{width - inset - 94 + index * 13}" y="198" width="10" height="9" rx="2" fill="{color}"/>')
    chart.append(f'<text x="{width - inset}" y="207" text-anchor="end">More</text></g></svg>')
    return "\n".join(chart) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, help="Use a saved GitHub calendar response")
    args = parser.parse_args()

    if args.html:
        html = args.html.read_text(encoding="utf-8")
        current_date = None
    else:
        request = Request(CALENDAR_URL, headers={"Accept": "text/html", "User-Agent": "LuvZian profile activity"})
        with urlopen(request, timeout=20) as response:
            html = response.read().decode("utf-8")
        current_date = datetime.now(timezone.utc).date()

    start, end, days = read_calendar(html, current_date)
    outputs = {}
    for theme, palette in PALETTES.items():
        suffix = "-light" if theme == "light" else ""
        for layout, width in (("", 960), ("-mobile", 560)):
            outputs[f"activity{layout}{suffix}.svg"] = render_svg(start, end, days, width, palette)
    for name, svg in outputs.items():
        (ASSETS / name).write_text(svg, encoding="utf-8")
    print(f"Rendered {start} to {end}: {sum(day[2] for day in days):,} public contributions")


if __name__ == "__main__":
    main()
