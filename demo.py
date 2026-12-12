"""Render paired policy decisions for a synthetic garment, locally and offline."""

from html import escape
from pathlib import Path
from fitexpert import recommend


def card(values, fabric):
    sections = []
    for title, policy in (("Standard · 85%", False), ("Conservative · 80%", True)):
        result = recommend(*values, fabric=fabric, policy_bias=policy)
        decision = escape(result.verdict + " · " + (result.size or "No size"))
        sections.append(
            f"<article><small>{title}</small><h2>{decision}</h2><p>{escape(result.reason)}</p></article>"
        )
    return f"<section><h3>{fabric.replace('_', ' ').title()} · {' / '.join(map(str, values))}</h3><div>{''.join(sections)}</div></section>"


def render():
    cases = [
        ((32.5, 25.5, 35.5), "lace_overlay"),
        ((31, 24, 34), "silk_charmeuse"),
        ((44, 35, 45), "jersey_knit"),
        ((44, 35, 45), "beaded_embellished"),
    ]
    return (
        """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>FitExpert | Sizing decisions</title>
<style>
body{font:17px/1.55 system-ui;margin:3rem auto;padding:0 5%;max-width:940px;background:#f7f5ee;color:#182f30}
small{font:600 13px monospace;color:#046355;text-transform:uppercase;letter-spacing:.06em}
h1{font:normal clamp(2.2rem,6vw,4rem)/1.1 Georgia;margin:.6em 0}
h2{font-size:1.3rem;margin:.6em 0}h3{margin:2em 0 .7em}p{max-width:65ch}
div{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,310px),1fr));gap:1rem}
article{background:white;border-top:3px solid #9daaa1;padding:1.2rem}
article+article{background:#e2f1ea;border-color:#046355}
</style></head><body><small>FitExpert / Synthetic examples</small>
<h1>When does the size change?</h1>
<p>Compare the same garment under two return policies. Measurements are bust, waist and hips in inches. The last two examples isolate the effect of fabric stretch.</p>
"""
        + "".join(card(values, fabric) for values, fabric in cases)
        + "</body></html>"
    )


if __name__ == "__main__":
    Path("sizing-demo.html").write_text(render(), encoding="utf-8")
    print("Open sizing-demo.html in your browser.")
