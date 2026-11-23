#!/usr/bin/env python3
"""Rebuild the TynePlaces "Next 7 days" section from next-7-days.json.

Writes next-7-days.html (full page) and replaces the block between
<!-- next-7-days:start --> and <!-- next-7-days:end --> in index.html.

Usage:
  python3 build_next_7_days.py                 # use window in the JSON
  python3 build_next_7_days.py --today 2026-10-06
      # roll the window to today..today+6 (Europe/London date), write it
      # back to the JSON, and drop items that no longer touch the window.
Standard library only. Exit code 1 on invalid data; nothing is written then.
"""
import argparse, html, json, re, sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "next-7-days.json"
PAGE = ROOT / "next-7-days.html"
HOME = ROOT / "index.html"
START, END = "<!-- next-7-days:start -->", "<!-- next-7-days:end -->"
REQUIRED = ("date", "title", "place", "category", "summary", "url", "source")
HOME_LIMIT = 5
SOON_LIMIT = 3
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
LONG_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
LONG_MONTHS = ["January", "February", "March", "April", "May", "June", "July",
               "August", "September", "October", "November", "December"]

e = lambda s: html.escape(str(s), quote=True)
d_iso = lambda s: date.fromisoformat(s)
short = lambda d: f"{DAYS[d.weekday()]} {d.day} {MONTHS[d.month-1]}"
long_ = lambda d: f"{LONG_DAYS[d.weekday()]} {d.day} {LONG_MONTHS[d.month-1]} {d.year}"


def window_label(a, b):
    if a.month == b.month and a.year == b.year:
        return f"{LONG_DAYS[a.weekday()]} {a.day} to {LONG_DAYS[b.weekday()]} {b.day} {LONG_MONTHS[b.month-1]} {b.year}"
    return f"{long_(a)} to {long_(b)}"


def when(item):
    a = d_iso(item["date"])
    b = d_iso(item["end_date"]) if item.get("end_date") else None
    if not b or b == a:
        return f'<time datetime="{a.isoformat()}">{short(a)}</time>'
    if a.month == b.month:
        txt = f"{DAYS[a.weekday()]} {a.day} – {short(b)}"
    else:
        txt = f"{short(a)} – {short(b)}"
    return f'<time datetime="{a.isoformat()}/{b.isoformat()}">{txt}</time>'


def validate(data):
    errs = []
    for i, it in enumerate(data.get("items", []) + data.get("coming_soon", [])):
        for k in REQUIRED:
            if not str(it.get(k, "")).strip():
                errs.append(f"item {i} ({it.get('title','?')}): missing {k}")
        for k in ("date", "end_date"):
            if it.get(k):
                try: d_iso(it[k])
                except ValueError: errs.append(f"item {i}: bad {k} {it[k]!r}")
        if it.get("url") and not re.match(r"^https?://", it["url"]):
            errs.append(f"item {i}: url must be http(s)")
        if it.get("end_date") and it.get("date") and it["end_date"] < it["date"]:
            errs.append(f"item {i}: end_date before date")
    return errs


def in_window(it, a, b):
    s = d_iso(it["date"]); f = d_iso(it["end_date"]) if it.get("end_date") else s
    return s <= b and f >= a


def li(it):
    return (f'<li class="wk-item">'
            f'<p class="wk-meta">{when(it)} · {e(it["place"])}</p>'
            f'<p class="wk-title"><a href="{e(it["url"])}">{e(it["title"])}</a></p>'
            f'<p class="wk-sum">{e(it["summary"])} <span class="muted">Source: {e(it.get("source", ""))}.</span></p>'
            f'</li>')


def section(data, items, home):
    a, b = d_iso(data["window_start"]), d_iso(data["window_end"])
    shown = items[:HOME_LIMIT] if home else items
    out = [f'<section class="week" id="next-7-days" aria-labelledby="next-7-days-h">',
           f'  <h2 id="next-7-days-h">Next 7 days</h2>',
           f'  <p class="wk-window muted">{e(window_label(a, b))} · updated {e(short(d_iso(data["generated"])))}</p>']
    soon_exists = any(d_iso(c["date"]) > b for c in data.get("coming_soon", []))
    if shown:
        out.append('  <ul class="wk-list">' + "".join(li(i) for i in shown) + '</ul>')
    else:
        out.append('  <p class="wk-empty">Nothing dated on the coast this week that we have checked.' + (' Later deadlines are listed below.' if soon_exists else '') + '</p>')
    soon = [c for c in data.get("coming_soon", []) if d_iso(c["date"]) > b][:SOON_LIMIT]
    if home:
        more = f' and {len(items) - HOME_LIMIT} more' if len(items) > HOME_LIMIT else ''
        out.append(f'  <p class="wk-more"><a class="cta" href="next-7-days.html">Full week{more}</a></p>')
    if soon:
        bits = "; ".join(f'<a href="{e(c["url"])}">{e(c["title"])}</a>, {e(short(d_iso(c["date"])))}' for c in soon)
        out.append(f'  <p class="note wk-soon"><span class="small-caps">Coming soon</span> · {bits}.</p>')
    out.append('</section>')
    return "\n".join(out)


PAGE_TMPL = """<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>TynePlaces — next 7 days</title>
<meta name="description" content="Dated events and deadlines in North Shields, Tynemouth, Whitley Bay and Cullercoats, {label}.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Crimson+Pro:ital,wght@0,400;0,700;1,400&family=IBM+Plex+Mono:wght@400&family=Playfair+Display:wght@700&display=swap">
<link rel="stylesheet" href="tokens.css">
<style>
/* Hallmark · Long Document · Newsprint · nav: N6 · footer: Ft4 · generated by build_next_7_days.py, do not hand-edit */
*, *::before, *::after {{ box-sizing: border-box; }}
html, body {{ overflow-x: clip; }}
html {{ background: var(--color-paper); color: var(--color-ink); -webkit-text-size-adjust: 100%; }}
body {{ margin: 0; padding-inline: max(var(--page-gutter), env(safe-area-inset-left)) max(var(--page-gutter), env(safe-area-inset-right)); font-family: var(--font-body); font-weight: var(--body-weight); font-size: var(--text-base); line-height: var(--lh-relaxed); font-variant-numeric: oldstyle-nums; background: var(--color-paper); color: var(--color-ink); }}
h1, h2 {{ font-family: var(--font-display); font-weight: var(--display-weight); font-style: var(--display-style); letter-spacing: var(--tracking-display); color: var(--color-ink); overflow-wrap: anywhere; min-width: 0; text-wrap: balance; margin: 0; }}
p, ul {{ margin: 0; }}
a {{ color: var(--color-accent); text-decoration-line: underline; text-decoration-thickness: var(--rule-hair); text-underline-offset: var(--space-3xs); }}
a:hover {{ color: var(--color-ink); text-decoration-thickness: var(--rule-fine); }}
a:focus-visible {{ outline: var(--rule-focus) solid var(--color-focus); outline-offset: var(--rule-fine); text-decoration: none; }}
a:active {{ color: var(--color-ink-2); }}
.cta {{ white-space: nowrap; }}
.muted {{ color: var(--color-muted); }}
.small-caps {{ font-variant-caps: all-small-caps; letter-spacing: var(--tracking-label); }}
.note {{ border-block-start: var(--rule-hair) solid var(--color-rule-2); padding-block-start: var(--space-xs); color: var(--color-neutral); }}
.nav-mast {{ display: grid; gap: var(--space-2xs); max-width: var(--page-max); margin-inline: auto; padding-block: var(--space-md) 0; text-align: center; }}
.mast-line {{ font-family: var(--font-outlier); font-size: var(--text-sm); letter-spacing: var(--tracking-label); line-height: var(--lh-snug); color: var(--color-muted); }}
.mast-name {{ font-family: var(--font-display); font-weight: var(--display-weight); font-size: var(--text-display-s); line-height: var(--lh-tight); letter-spacing: var(--tracking-display); color: var(--color-ink); text-decoration: none; justify-self: center; }}
.mast-name:hover {{ color: var(--color-ink); }}
.mast-nav ul {{ display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: var(--space-2xs) var(--space-md); list-style: none; padding: 0; margin: var(--space-2xs) 0 0; }}
.mast-nav a {{ white-space: nowrap; line-height: 1; font-variant-caps: all-small-caps; letter-spacing: var(--tracking-label); font-size: var(--text-md); }}
.mast-rule {{ border: 0; border-block: var(--rule-hair) solid var(--color-rule-2); block-size: var(--space-3xs); margin: var(--space-sm) 0 0; }}
.doc {{ max-width: var(--measure); margin-inline: auto; padding-block: var(--space-xl) var(--space-3xl); }}
{week_css}
.foot-dense {{ max-width: var(--page-max); margin-inline: auto; padding-block: var(--space-lg) var(--space-xl); border-block-start: var(--rule-hair) solid var(--color-rule-2); font-family: var(--font-outlier); font-size: var(--text-sm); line-height: var(--lh-normal); color: var(--color-neutral); }}
.foot-dense a {{ white-space: nowrap; color: var(--color-accent); }}
.foot-dense a:hover {{ color: var(--color-ink); }}
@media (prefers-reduced-motion: reduce) {{ *, *::before, *::after {{ animation: none; transition: none; scroll-behavior: auto; }} }}
</style>
</head>
<body>
<header class="nav-mast">
  <p class="mast-line">Next 7 days · {dateline} · North of the Tyne</p>
  <a class="mast-name" href="index.html">TynePlaces</a>
  <nav class="mast-nav" aria-label="Primary">
    <ul><li><a href="index.html#places">Places</a></li><li><a href="next-7-days.html" aria-current="page">Next 7 days</a></li><li><a href="voice-guide.html">Voice</a></li><li><a href="about/">About</a></li></ul>
  </nav>
  <hr class="mast-rule" aria-hidden="true">
</header>
<main class="doc">
{section}
</main>
<footer class="foot-dense">
  <p>TynePlaces.com · next 7 days. Every item links to the source we checked. Dates are Europe/London. Built from <a href="next-7-days.json">next-7-days.json</a> by build_next_7_days.py · <a href="index.html">Home</a>.</p>
</footer>
</body>
</html>
"""

# Shared section CSS (tokens only). Same rules are injected into index.html.
WEEK_CSS = """/* Next 7 days · generated list, tokens only */
.week { padding-block: var(--space-md) var(--space-lg); border-block-end: var(--rule-hair) solid var(--color-rule-2); }
.week h2 { font-size: var(--text-display-s); line-height: var(--lh-tight); }
.wk-window { margin-block-start: var(--space-2xs); font-variant-caps: all-small-caps; letter-spacing: var(--tracking-label); }
.wk-list { list-style: none; padding: 0; margin-block-start: var(--space-sm); }
.wk-item { border-block-start: var(--rule-hair) solid var(--color-rule-2); padding-block: var(--space-xs); }
.wk-meta { font-variant-caps: all-small-caps; letter-spacing: var(--tracking-label); color: var(--color-muted); font-variant-numeric: lining-nums; }
.wk-title { font-weight: var(--strong-weight); line-height: var(--lh-snug); }
.wk-sum { color: var(--color-neutral); }
.wk-item p + p { margin-block-start: 0; }
.wk-meta, .wk-window { line-height: var(--lh-snug); }
.wk-empty, .wk-more, .wk-soon { margin-block-start: var(--space-sm); }
.doc > .week:last-child { border-block-end: 0; }"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--today", help="YYYY-MM-DD; roll window to today..today+6")
    args = ap.parse_args()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    if args.today:
        t = d_iso(args.today)
        data["window_start"], data["window_end"] = t.isoformat(), (t + timedelta(days=6)).isoformat()
        data["generated"] = t.isoformat()
    a, b = d_iso(data["window_start"]), d_iso(data["window_end"])
    data["window_label"] = window_label(a, b)
    errs = validate(data)
    if errs:
        print("Invalid next-7-days.json:\n  " + "\n  ".join(errs), file=sys.stderr); sys.exit(1)
    soon = data.get("coming_soon", [])
    promoted = [c for c in soon if in_window(c, a, b)]          # now inside the window
    data["coming_soon"] = sorted((c for c in soon if d_iso(c["date"]) > b), key=lambda c: (c["date"], c["title"]))
    keep = [i for i in data["items"] + promoted if in_window(i, a, b)]  # past items drop off
    seen, items = set(), []
    for i in sorted(keep, key=lambda i: (i["date"], i["title"])):
        k = (i["date"], i["title"])
        if k not in seen: seen.add(k); items.append(i)
    data["items"] = items
    DATA.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    PAGE.write_text(PAGE_TMPL.format(label=e(data["window_label"]), dateline=e(long_(d_iso(data["generated"]))),
                                     week_css=WEEK_CSS, section=section(data, data["items"], home=False)), encoding="utf-8")

    home = HOME.read_text(encoding="utf-8")
    block = f"{START}\n{section(data, data['items'], home=True)}\n{END}"
    css_block = f"/* next-7-days:css:start */\n{WEEK_CSS}\n/* next-7-days:css:end */"
    if START in home:
        home = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, home, flags=re.S)
    else:
        home = home.replace('<main class="doc">\n', '<main class="doc">\n' + block + "\n", 1)
    if "/* next-7-days:css:start */" in home:
        home = re.sub(r"/\* next-7-days:css:start \*/.*?/\* next-7-days:css:end \*/", lambda m: css_block, home, flags=re.S)
    else:
        home = home.replace("@media (min-width: 40rem) {", css_block + "\n\n@media (min-width: 40rem) {", 1)
    HOME.write_text(home, encoding="utf-8")
    print(f"Window {data['window_label']}: {len(data['items'])} item(s), {len(data['coming_soon'])} coming soon. Wrote {PAGE.name}, {HOME.name}.")


if __name__ == "__main__":
    main()
