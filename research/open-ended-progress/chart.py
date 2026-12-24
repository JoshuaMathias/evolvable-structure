"""Draw the two charts from what ``analyse.py result`` printed: ``python chart.py result.json FOLDER``. Written before any counted program was scored, so the form can't follow the outcome.
``problems.svg`` has one dot for each problem and the mean with its interval; ``sessions.svg`` has the mean after each session."""
import json
import sys
from html import escape
from pathlib import Path

WORTH = 55    # the smallest gain worth ESOI's cost, from the protocol
STYLE = """<style>
text{font-family:system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;fill:#191919;font-size:14px}.soft{fill:#666}.surface{fill:#fff}.grid{stroke:#e3e3e3}.even{stroke:#666;stroke-width:1.5}.worth{stroke:#666;stroke-width:1.5;stroke-dasharray:4 4}
.dot{fill:#257de0;stroke:#fff;stroke-width:2}.line{stroke:#257de0;stroke-width:2;fill:none}.band{stroke:#257de0;stroke-width:3;stroke-linecap:round}.title{font-size:17px;font-weight:600}
@media (prefers-color-scheme:dark){text{fill:#efefef}.soft{fill:#9c9c9c}.surface{fill:#191919}.grid{stroke:#333}.even,.worth{stroke:#9c9c9c}.dot{fill:#338ced;stroke:#191919}.line,.band{stroke:#338ced}}
</style>"""
WIDE, LEFT, RIGHT = 760, 60, 700


def across(share: float) -> float:
    """Where a share in percent stands from left to right."""
    return LEFT + (RIGHT - LEFT) * share / 100


def page(height: int, title: str, told: str, body: list[str]) -> str:
    """A whole picture with its words for people who can't see it."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDE} {height}" role="img" aria-labelledby="t d"><title id="t">{escape(title)}</title><desc id="d">{escape(told)}</desc>{STYLE}'
            f'<rect class="surface" width="{WIDE}" height="{height}"/><text class="title" x="24" y="32">{escape(title)}</text>' + "".join(body) + "</svg>\n")


def problems(result: dict) -> str:
    """One dot for each problem, stacked where they would cover each other, and below them the mean with its interval."""
    main, base = result["main"], 230
    low, high, mean = (50 + 100 * v for v in (*main["interval"], main["mean"]))
    body = [f'<line class="grid" x1="{across(v)}" x2="{across(v)}" y1="80" y2="{base + 50}"/><text class="soft" x="{across(v)}" y="{base + 72}" text-anchor="middle">{v}%</text>' for v in (0, 25, 75, 100)]
    body += [f'<line class="even" x1="{across(50)}" x2="{across(50)}" y1="80" y2="{base + 50}"/><text class="soft" x="{across(50)}" y="{base + 72}" text-anchor="middle">50%, equal</text>',
             f'<line class="worth" x1="{across(WORTH)}" x2="{across(WORTH)}" y1="80" y2="{base + 50}"/><text class="soft" x="{across(WORTH) + 6}" y="92">{WORTH}%: worth its cost</text>',
             f'<text class="soft" x="{LEFT}" y="62">← instructions file did better</text><text class="soft" x="{RIGHT}" y="62" text-anchor="end">ESOI did better →</text>']
    height: dict[int, int] = {}
    for name, value in sorted(main["each"].items(), key=lambda pair: pair[1]):
        place = round((50 + 100 * value) / 2)
        height[place] = height.get(place, 0) + 1
        body.append(f'<circle class="dot" cx="{across(2 * place):.1f}" cy="{base - 13 * height[place] + 6}" r="6"><title>{escape(name)}: {50 + 100 * value:.0f}%</title></circle>')
    body += [f'<line class="band" x1="{across(low):.1f}" x2="{across(high):.1f}" y1="{base + 22}" y2="{base + 22}"/><circle class="dot" cx="{across(mean):.1f}" cy="{base + 22}" r="8"/>',
             f'<text x="{across(max(high, WORTH)) + 14:.1f}" y="{base + 27}">mean {mean:.0f}% (95% interval {low:.0f} to {high:.0f})</text>',
             f'<text class="soft" x="24" y="{base + 104}">Each dot is one of {main["problems"]} programming contest problems, after four 10-minute sessions.</text>',
             f'<text class="soft" x="24" y="{base + 124}">Its place is the share of 50 hidden inputs on which ESOI\'s program scored better; a tie counts half.</text>']
    return page(base + 142, "How often did ESOI's program do better?", f"Over {main['problems']} problems, ESOI's program did better on {mean:.0f}% of hidden inputs on average, 95% interval {low:.0f} to {high:.0f}; 50% is equal.", body)


def sessions(result: dict) -> str:
    """The mean and its interval after each session: thirty problems up to the fourth, then those that went on."""
    first = [(int(n), v) for n, v in result["by_session"].items() if v["problems"]]
    after = [(int(n), v) for n, v in result["longer"].items() if v["problems"] and int(n) > 4]
    last, top, bottom = (after or first)[-1][0], 80, 300
    x, y = (lambda n: 90 + (n - 1) * 590 / max(last - 1, 1)), (lambda share: bottom - (share - 20) * (bottom - top) / 60)
    body = [f'<line class="{"even" if v == 50 else "grid"}" x1="70" x2="{RIGHT}" y1="{y(v)}" y2="{y(v)}"/><text class="soft" x="62" y="{y(v) + 5}" text-anchor="end">{v}%</text>' for v in (20, 35, 50, 65, 80)]
    for group in (first, after):
        body.append('<path class="line" d="M' + "L".join(f'{x(n):.1f} {y(50 + 100 * v["mean"]):.1f}' for n, v in group) + '"/>' if group else "")
        for n, v in group:
            low, high, mean = (min(max(50 + 100 * w, 20), 80) for w in (*v["interval"], v["mean"]))
            body.append(f'<line class="line" x1="{x(n):.1f}" x2="{x(n):.1f}" y1="{y(low):.1f}" y2="{y(high):.1f}"/><circle class="dot" cx="{x(n):.1f}" cy="{y(mean):.1f}" r="6"/><text class="soft" x="{x(n):.1f}" y="{bottom + 22}" text-anchor="middle">{n}</text>')
    kept = f'; from session 5 on, only the {after[0][1]["problems"]} problems that went on' if after else ""
    body.append(f'<text class="soft" x="24" y="62">Share of hidden inputs on which ESOI\'s program did better than the instructions file\'s; lines are 95% intervals</text><text class="soft" x="24" y="{bottom + 52}">After session: {first[0][1]["problems"]} problems{kept}.</text>')
    return page(bottom + 70, "Does the difference grow with more sessions?", "The same numbers stand in the table of the report.", body)


if __name__ == "__main__":
    result, folder = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), Path(sys.argv[2])
    for name, draw in (("problems", problems), ("sessions", sessions)):
        (folder / f"{name}.svg").write_text(draw(result), encoding="utf-8")
