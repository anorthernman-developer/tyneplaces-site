#!/usr/bin/env python3
"""Weekly one-page foldable fanzine ("The Fold"): A4 landscape, 8-panel zine fold.

Compiles the top stories from every edition in a date range, with reliability scores.
Usage: build_fanzine.py START END [--issue N]   e.g. build_fanzine.py 2026-11-13 2026-11-17 --issue 1
Writes fanzine/END.html (print-ready) and, with Chrome, fanzine/tyneplaces-fanzine-END.pdf.
Imposition (top row printed upside down):   5 | 4 | 3 | 2
                                             6 | 7 | 8 back | 1 front
"""
import html, io, json, re, subprocess, sys, base64
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://anorthernman-developer.github.io/tyneplaces-site"
A, B = date.fromisoformat(sys.argv[1]), date.fromisoformat(sys.argv[2])
ISSUE = sys.argv[sys.argv.index("--issue") + 1] if "--issue" in sys.argv else B.strftime("%Y-%m-%d")
e = lambda s: html.escape(str(s), quote=True)
MON = "January February March April May June July August September October November December".split()
DAYS = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()
longd = lambda d: f"{DAYS[d.weekday()]} {d.day} {MON[d.month-1]} {d.year}"
shortd = lambda d: f"{DAYS[d.weekday()][:3]} {d.day} {MON[d.month-1][:3]}"
strip = lambda s: re.sub(r"<[^>]+>", "", s)

def words(s, n):
    w = strip(s).split()
    return " ".join(w[:n]) + ("…" if len(w) > n else "")

# gather stories with scores; a story repeated across editions keeps its latest version
pool = []
for ed in sorted((ROOT / "editions").iterdir()):
    try: d = date.fromisoformat(ed.name)
    except ValueError: continue
    if not (A <= d <= B) or not (ed / "stories.json").exists(): continue
    sc = {}
    if (ed / "scores.json").exists():
        sc = {x["slug"]: x for x in json.loads((ed / "scores.json").read_text())["scores"]}
    for i, s in enumerate(json.loads((ed / "stories.json").read_text())):
        s = dict(s, edition=d, order=i, sc=sc.get(s["slug"]),
                 url=f"{SITE}/editions/{d.isoformat()}/{s['slug']}.html")
        pool.append(s)
if not pool: sys.exit("no stories in range")

# one story per running thread: keep the latest Meadow Well, ramp etc. (same first word of slug + category)
seen, uniq = set(), []
for s in sorted(pool, key=lambda s: (s["edition"], -s["order"]), reverse=True):
    key = (s["category"], s["slug"].split("-")[0])
    if key in seen: continue
    seen.add(key); uniq.append(s)
LISTINGS = ("What’s on", "Weather", "Weather and travel")
lead = next(s for s in uniq if s["edition"] == B and s["order"] == 0) if any(s["edition"] == B for s in uniq) else uniq[0]
rest = [s for s in uniq if s is not lead]
score = lambda s: s["sc"]["score"] if s["sc"] else 0
features = sorted([s for s in rest if s["category"] not in LISTINGS], key=lambda s: (-score(s), s["order"]))
top, brief = features[:6], (features[6:12] + [s for s in rest if s["category"] in LISTINGS])[:6]

n7 = json.loads((ROOT / "next-7-days.json").read_text())
coming = [c for c in n7["coming_soon"] if date.fromisoformat(c["date"]) > B][:8]
coming += [i for i in n7["items"] if date.fromisoformat(i["date"]) > B][: max(0, 8 - len(coming))]
coming.sort(key=lambda c: c["date"])

def badge(s):
    if not s["sc"]: return '<span class="badge">unscored</span>'
    return f'<span class="badge b-{s["sc"]["band"].lower()}">{s["sc"]["score"]}<i>{s["sc"]["band"]}</i></span>'

def story(s, n=34):
    return (f'<article class="st"><p class="cat">{e(s["category"])} · {e(s["place"].split("(")[0].strip())} {badge(s)}</p>'
            f'<h3>{e(s["headline"])}</h3><p>{e(words(s["summary"], n))}</p></article>')

def img_tag(s):
    p = ROOT / "images" / "stories" / f"{s['slug']}.png"
    if not p.exists(): return ""
    return f'<img class="cover-img" src="../images/stories/{s["slug"]}.png" alt="{e(s.get("alt", ""))}">'

def qr_svg(url):
    try:
        import qrcode, qrcode.image.svg
        img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
        buf = io.BytesIO(); img.save(buf)
        return buf.getvalue().decode().split("?>", 1)[-1]
    except Exception:
        return ""

scored = [s for s in [lead] + top if s["sc"]]
avg = round(sum(score(s) for s in scored) / len(scored)) if scored else None
para1 = words(lead["body"][1] if len(lead.get("body", [])) > 1 else "", 55)

panels = {
 1: f'''<div class="p-cover"><p class="zine-kicker">The Fold · issue {e(ISSUE)}</p><h1 class="zine-mast">TynePlaces</h1>
     <p class="zine-dates">{shortd(A)} – {shortd(B)} {B.year}</p>{img_tag(lead)}
     <p class="cat">{e(lead["category"])} {badge(lead)}</p><h2>{e(lead["headline"])}</h2>
     <p class="zine-foot">North Shields · Tynemouth · Cullercoats · Whitley Bay</p></div>''',
 2: f'''<p class="pn">Lead story</p><h2>{e(lead["headline"])}</h2><p class="cat">{badge(lead)} {len(lead["sources"])} sources</p>
     <p><b>{e(words(lead["summary"], 60))}</b></p><p>{e(para1)}</p><p class="url">Full story and sources: {e(lead["url"].replace("https://", ""))}</p>''',
 3: "".join(story(s) for s in top[0:2]),
 4: "".join(story(s) for s in top[2:4]),
 5: "".join(story(s) for s in top[4:6]),
 6: '<p class="pn">In brief</p><ul class="brief">' + "".join(
     f'<li>{badge(s)} <b>{e(s["category"])}</b> {e(words(s["headline"], 18))}</li>' for s in brief) + "</ul>",
 7: '<p class="pn">Coming up</p><ul class="coming">' + "".join(
     f'<li><b>{shortd(date.fromisoformat(c["date"]))}</b> {e(c["title"])}</li>' for c in coming) +
     f'</ul><p class="small">Dates as listed in the {shortd(B)} edition. Check before you go.</p>',
 8: f'''<p class="pn">How we score</p><p class="small">Every story gets a source reliability score out of 100: the kind of source,
     how many independent publishers back it, how fresh it is, and two judgements from the JEV model (directness and overall reliability).</p>
     <ul class="key"><li><span class="badge b-a">80+<i>A</i></span> Strong</li><li><span class="badge b-b">65+<i>B</i></span> Good</li>
     <li><span class="badge b-c">50+<i>C</i></span> Fair</li><li><span class="badge b-d">&lt;50<i>D</i></span> Thin, treat with care</li></ul>
     <p class="small">This issue's average: <b>{avg if avg is not None else "n/a"}</b>.</p>
     <div class="qr">{qr_svg(SITE + "/")}</div>
     <p class="small center">Read every source online<br>{e(SITE.replace("https://", ""))}</p>
     <p class="tiny center">TynePlaces · out Wednesday and Saturday mornings · The Fold is the weekly one-sheet. Print on A4, fold, cut one slit.</p>''',
}
order_top, order_bottom = [5, 4, 3, 2], [6, 7, 8, 1]
cell = lambda n, flip: f'<section class="panel{" flip" if flip else ""}" data-page="{n}">{panels[n]}<span class="folio">{n if n not in (1, 8) else ""}</span></section>'

doc = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Fold, issue {e(ISSUE)} · TynePlaces weekly fanzine, {shortd(A)} – {shortd(B)} {B.year}</title>
<meta name="description" content="One-sheet foldable TynePlaces fanzine: the week's top stories for North Shields, Tynemouth, Cullercoats and Whitley Bay, with source reliability scores.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=IBM+Plex+Sans:wght@400;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,700;1,8..60,400&display=swap">
<link rel="stylesheet" href="zine.css">
</head>
<body>
<div class="screen-only howto">
  <p><a href="./">← All issues</a> · <a href="tyneplaces-fanzine-{B.isoformat()}.pdf">Download the PDF</a> · <a href="../about/fanzine.html">How to fold it</a></p>
  <p>Print on one sheet of A4, landscape, at 100% (no scaling), single-sided. The top row prints upside down on purpose.</p>
</div>
<main class="sheet" aria-label="Fanzine sheet">
{"".join(cell(n, True) for n in order_top)}
{"".join(cell(n, False) for n in order_bottom)}
</main>
</body>
</html>
'''
out = ROOT / "fanzine" / f"{B.isoformat()}.html"
out.write_text(doc)
print("wrote", out.relative_to(ROOT), f"lead={lead['slug'][:40]} top={len(top)} brief={len(brief)} coming={len(coming)} avg={avg}")
pdf = ROOT / "fanzine" / f"tyneplaces-fanzine-{B.isoformat()}.pdf"
r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=8000", f"--print-to-pdf={pdf}", out.resolve().as_uri()], capture_output=True, text=True)
print("pdf", pdf.relative_to(ROOT) if pdf.exists() else "FAILED " + r.stderr[-300:])

# issue list page
zs = sorted((ROOT / "fanzine").glob("20*.html"), reverse=True)
lis = "".join(f'<li class="wk-item"><p class="wk-title"><a href="{z.name}">The Fold · week to {longd(date.fromisoformat(z.stem))}</a></p><p class="wk-sum"><a href="tyneplaces-fanzine-{z.stem}.pdf">Print-ready PDF (A4)</a></p></li>' for z in zs)
(ROOT / "fanzine" / "index.html").write_text(f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>The Fold: weekly fanzine — TynePlaces</title>
<meta name="description" content="The Fold: TynePlaces' weekly one-sheet foldable fanzine with the week's best-sourced stories and their reliability scores.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=IBM+Plex+Sans:wght@400;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,700;1,8..60,400&display=swap">
<link rel="stylesheet" href="../tokens.css">
<link rel="stylesheet" href="../newspaper.css">
</head>
<body>
<header class="nav-mast">
  <p class="mast-line">The Fold · weekly fanzine · out with the Saturday edition</p>
  <a class="mast-name" href="../index.html">TynePlaces</a>
  <nav class="mast-nav" aria-label="Primary">
    <ul><li><a href="../index.html">Latest</a></li><li><a href="../next-7-days.html">Next 7 days</a></li><li><a href="./">Fanzine</a></li><li><a href="../archive.html">Archive</a></li><li><a href="../about/">About</a></li></ul>
  </nav>
  <hr class="mast-rule" aria-hidden="true">
</header>
<main class="doc">
  <section class="week">
    <h2>The Fold</h2>
    <p class="wk-window muted">One sheet of A4, eight pages when folded. The week's best-sourced stories with their reliability scores. <a href="../about/fanzine.html">How to print and fold it</a>.</p>
    <ul class="wk-list">
{lis}
    </ul>
  </section>
</main>
<footer class="foot-dense">
  <p>TynePlaces · twice-weekly local gazette for North Shields, Tynemouth, Cullercoats and Whitley Bay, out Wednesday and Saturday mornings. <a href="../index.html">Latest</a> · <a href="../about/">About</a> · <a href="../about/scoring.html">How we score</a>.</p>
</footer>
</body>
</html>
''')
print("wrote fanzine/index.html")
