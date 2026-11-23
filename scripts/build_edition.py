#!/usr/bin/env python3
"""Build a TynePlaces Tide Press edition: story pages, edition index, front page,
Next 7 days page and archive page. Usage: build_edition.py YYYY-MM-DD

Editions run Wednesday and Saturday mornings from 25 November 2026. Each one covers the days
since the previous edition (Wed: Sat-Tue, Sat: Wed-Fri). Reliability scores come from
editions/DATE/scores.json, written by scripts/score_sources.py."""
import html, json, sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://anorthernman-developer.github.io/tyneplaces-site"
CADENCE_START = date(2026, 11, 25)   # first Wednesday/Saturday edition
D = date.fromisoformat(sys.argv[1])
ED = ROOT / "editions" / D.isoformat()
stories = json.loads((ED / "stories.json").read_text())
n7 = json.loads((ROOT / "next-7-days.json").read_text())
_sc = ED / "scores.json"
SCORES = {x["slug"]: x for x in json.loads(_sc.read_text())["scores"]} if _sc.exists() else {}

def since_previous(d):
    """First day this edition covers: the day after the previous Wednesday or Saturday edition."""
    k = next(k for k in range(1, 8) if (d - timedelta(days=k)).weekday() in (2, 5))
    return d - timedelta(days=k - 1)
e = lambda s: html.escape(str(s), quote=True)
DAYS = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()
MON = "January February March April May June July August September October November December".split()
longd = lambda d: f"{DAYS[d.weekday()]} {d.day} {MON[d.month-1]} {d.year}"
shortd = lambda d: f"{DAYS[d.weekday()][:3]} {d.day} {MON[d.month-1][:3]}"
plain = lambda d: f"{d.day} {MON[d.month-1]} {d.year}"
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=IBM+Plex+Sans:wght@400;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,700;1,8..60,400&display=swap">'

def head(title, desc, pre, extra=""):
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{FONTS}
<link rel="stylesheet" href="{pre}tokens.css">
<link rel="stylesheet" href="{pre}newspaper.css">
{extra}
</head>
<body>
<header class="nav-mast">
  <p class="mast-line">{longd(D)} · Out Wednesday and Saturday mornings · North of the Tyne</p>
  <a class="mast-name" href="{pre}index.html">TynePlaces</a>
  <nav class="mast-nav" aria-label="Primary">
    <ul><li><a href="{pre}index.html">Latest</a></li><li><a href="{pre}next-7-days.html">Next 7 days</a></li><li><a href="{pre}fanzine/">Fanzine</a></li><li><a href="{pre}archive.html">Archive</a></li><li><a href="{pre}about/">About</a></li></ul>
  </nav>
  <hr class="mast-rule" aria-hidden="true">
</header>
'''

def foot(pre):
    return f'''<footer class="foot-dense">
  <p>TynePlaces · twice-weekly local gazette for North Shields, Tynemouth, Cullercoats and Whitley Bay, out Wednesday and Saturday mornings. British English. Sourced and scored. Edition {longd(D)}. <a href="{pre}index.html">Latest</a> · <a href="{pre}next-7-days.html">Next 7 days</a> · <a href="{pre}archive.html">Archive</a> · <a href="{pre}about/">About</a> · <a href="{pre}about/scoring.html">How we score</a> · <a href="{pre}brand.html">Brand</a> · <a href="{pre}editions/{D.isoformat()}/">Edition {D.day} {MON[D.month-1][:3]}</a>.</p>
</footer>
</body>
</html>
'''

def pic(slug, alt, pre):
    return (f'<picture><source srcset="{pre}images/stories/{slug}.webp" type="image/webp">'
            f'<img src="{pre}images/stories/{slug}.png" alt="{e(alt)}" width="1600" height="900" loading="lazy" decoding="async"></picture>')

# story pages
for s in stories:
    pub = date.fromisoformat(s["date"])
    url = f"{SITE}/editions/{D.isoformat()}/{s['slug']}.html"
    ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": s["headline"],
          "description": s["summary"], "datePublished": s["date"], "dateModified": D.isoformat(),
          "author": {"@type": "Organization", "name": "TynePlaces"},
          "publisher": {"@type": "Organization", "name": "TynePlaces", "url": SITE},
          "articleSection": s["category"], "keywords": s["keywords"], "inLanguage": "en-GB",
          "contentLocation": {"@type": "Place", "name": s["place"]},
          "mainEntityOfPage": url, "url": url, "image": [f"{SITE}/images/stories/{s['slug']}.webp"],
          "isBasedOn": [x[0] for x in s["sources"]], "abstract": s["summary"],
          "publishingPrinciples": f"{SITE}/about/approach.html"}
    sc = SCORES.get(s["slug"])
    if sc:
        ld["contentRating"] = {"@type": "Rating", "name": "TynePlaces source reliability",
            "ratingValue": sc["score"], "bestRating": 100, "worstRating": 0,
            "ratingExplanation": f"Band {sc['band']} ({sc['band_label']}). Best source: {sc['parts']['type_label']}; "
                f"{sc['parts']['independent_publishers']} independent publisher(s); source {sc['parts']['source_age_days']} day(s) old"
                + ("; directness and overall judged by BeatAPI JEV 1.14." if sc.get("jev") else "; JEV unavailable, half marks."),
            "url": f"{SITE}/about/scoring.html"}
    extra = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n</script>'
    body = "\n".join(f"<p>{p}</p>" for p in s["body"])
    srcs = "\n".join(f'<li>{e(x[1])}</li>' if len(x) > 2 and x[2] == "unlinked" else f'<li><a href="{e(x[0])}">{e(x[1])}</a></li>' for x in s["sources"])
    rel = (f'<p class="reliability band-{sc["band"].lower()}"><span class="rel-score">{sc["score"]}<small>/100</small></span> '
           f'<span class="rel-text"><strong>Source reliability · Band {sc["band"]}, {e(sc["band_label"])}</strong><br>'
           f'Best source: {e(sc["parts"]["type_label"])} · {sc["parts"]["independent_publishers"]} independent publisher{"s" if sc["parts"]["independent_publishers"] != 1 else ""} · '
           f'<a href="../../about/scoring.html">How we score</a></span></p>') if sc else ""
    page = head(f"{s['headline']} — TynePlaces", s["summary"], "../../", extra) + f'''<article class="article-page">
  <p class="crumb"><a href="../../index.html">Latest</a> · <a href="./">Edition {D.day} {MON[D.month-1][:3]}</a> · {e(s["category"])}</p>
  <figure class="article-hero">{pic(s["slug"], s["alt"], "../../")}</figure>
  <header class="article-head">
    <p class="kicker">{e(s["category"])} · {e(s["place"])}</p>
    <h1>{e(s["headline"])}</h1>
    <p class="standfirst">{e(s["summary"])}</p>
    <p class="article-meta">Source date <time datetime="{s["date"]}">{plain(pub)}</time> · checked <time datetime="{D.isoformat()}">{plain(D)}</time> · North of the Tyne</p>
    {rel}
  </header>
  <div class="article-body">
{body}
  </div>
  <section class="sources" aria-labelledby="sources-h">
    <h2 id="sources-h">Sources</h2>
    <ol>
{srcs}
    </ol>
  </section>
  <p class="meta-footer">Category: {e(s["category"])} · Summary: {e(s["summary"])}<br>Keywords: {e(", ".join(s["keywords"]))} · Hashtags: {e(" ".join(s["hashtags"]))}</p>
</article>
''' + foot("../../")
    (ED / f"{s['slug']}.html").write_text(page)

# edition index
window = f" · covers {shortd(since_previous(D))} to {shortd(D)}" if D >= CADENCE_START else ""
relchip = lambda s: f' · <span class="rel-chip band-{SCORES[s["slug"]]["band"].lower()}">Reliability {SCORES[s["slug"]]["score"]} · {SCORES[s["slug"]]["band"]}</span>' if s["slug"] in SCORES else ""
items = "\n".join(f'<li class="wk-item"><p class="wk-meta">{e(s["category"])} · {e(s["place"])}{relchip(s)}</p><p class="wk-title"><a href="{s["slug"]}.html">{e(s["headline"])}</a></p><p class="wk-sum">{e(s["summary"])}</p></li>' for s in stories)
ld = {"@context": "https://schema.org", "@type": "ItemList", "name": f"TynePlaces edition {longd(D)}",
      "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/editions/{D.isoformat()}/{s['slug']}.html", "name": s["headline"]} for i, s in enumerate(stories)]}
extra = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n</script>'
(ED / "index.html").write_text(head(f"Edition · {longd(D)} — TynePlaces", f"Full {DAYS[D.weekday()]} edition for North Shields, Tynemouth, Cullercoats and Whitley Bay.", "../../", extra) + f'''<main class="doc">
  <section class="week">
    <h2>Edition · {longd(D)}</h2>
    <p class="wk-window muted">{len(stories)} stories · North Shields, Tynemouth, Cullercoats, Whitley Bay{window}</p>
    <ul class="wk-list">
{items}
    </ul>
    <p class="note"><a class="cta" href="../../index.html">Back to front page</a> · <a href="../../archive.html">Archive</a></p>
  </section>
</main>
''' + foot("../../"))

# Next 7 days
def when(it):
    a = date.fromisoformat(it["date"]); b = date.fromisoformat(it["end_date"]) if it.get("end_date") else None
    if not b or b == a: return f'<time datetime="{a}">{shortd(a)}</time>'
    return f'<time datetime="{a}/{b}">{shortd(a)} – {shortd(b)}</time>'
ws, we = date.fromisoformat(n7["window_start"]), date.fromisoformat(n7["window_end"])
wk = "\n".join(f'<li class="wk-item"><p class="wk-meta">{when(i)} · {e(i["place"])} · {e(i["category"])}</p><p class="wk-title"><a href="{e(i["url"])}">{e(i["title"])}</a></p><p class="wk-sum">{e(i["summary"])} <span class="muted">Source: {e(i["source"])}.</span></p></li>' for i in n7["items"])
soon = "; ".join(f'<a href="{e(c["url"])}">{e(c["title"])}</a>, {shortd(date.fromisoformat(c["date"]))}' for c in n7["coming_soon"])
ld = {"@context": "https://schema.org", "@type": "ItemList", "name": f"TynePlaces next 7 days, {n7['window_label']}",
      "itemListElement": [{"@type": "ListItem", "position": k + 1, "item": {"@type": "Event", "name": i["title"], "startDate": i["date"], **({"endDate": i["end_date"]} if i.get("end_date") else {}), "location": {"@type": "Place", "name": i["place"]}, "description": i["summary"], "url": i["url"]}} for k, i in enumerate(n7["items"])]}
extra = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n</script>'
(ROOT / "next-7-days.html").write_text(head("TynePlaces — next 7 days", f"Dated events and deadlines in North Shields, Tynemouth, Whitley Bay and Cullercoats, {n7['window_label']}.", "", extra) + f'''<main class="doc">
<section class="week" id="next-7-days" aria-labelledby="next-7-days-h">
  <h2 id="next-7-days-h">Next 7 days</h2>
  <p class="wk-window muted">{e(n7["window_label"])} · updated {shortd(D)}</p>
  <ul class="wk-list">
{wk}
  </ul>
  <p class="note wk-soon"><span class="small-caps label">Coming soon</span> · {soon}.</p>
  <p class="note">Machine-readable copy: <a href="next-7-days.json">next-7-days.json</a>.</p>
</section>
</main>
''' + foot(""))

# front page
lead, rest = stories[0], stories[1:]
spans = ["span-6", "span-6", "span-4", "span-4", "span-4", "span-6", "span-6", "span-4", "span-4", "span-4"]
cards = "\n".join(f'''  <a class="story-card {spans[k % len(spans)]}" href="editions/{D.isoformat()}/{s["slug"]}.html">
    <div class="thumb">{pic(s["slug"], s["alt"], "")}</div>
    <p class="kicker">{e(s["category"])}{relchip(s)}</p>
    <h2 class="hed">{e(s["headline"])}</h2>
    <p class="standfirst">{e(s["summary"])}</p>
  </a>''' for k, s in enumerate(rest))
rail = "\n".join(f'<li class="rail-item"><p class="rail-meta">{when(i)} · {e(i["place"].split(",")[0])}</p><a class="rail-title" href="{e(i["url"])}">{e(i["title"])}</a></li>' for i in n7["items"][:6])
dead = json.loads((ED / "deadlines.json").read_text())
deads = "\n".join(f'<li><span class="stamp">{e(x["stamp"])}</span>{x["html"]}</li>' for x in dead)
ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "TynePlaces", "url": SITE + "/",
      "description": "Twice-weekly local gazette for North Shields, Tynemouth, Cullercoats and Whitley Bay, out Wednesday and Saturday mornings.", "inLanguage": "en-GB"}
extra = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n</script>'
(ROOT / "index.html").write_text(head(f"TynePlaces — {longd(D)}", "Twice-weekly local gazette for North Shields, Tynemouth, Cullercoats and Whitley Bay, out Wednesday and Saturday mornings. Latest edition.", "", extra) + f'''<main class="page">
  <div class="edition-bar">
    <span>Edition · {longd(D)}</span>
    <span><a href="editions/{D.isoformat()}/">Full edition</a> · <a href="next-7-days.html">Next 7 days</a> · <a href="archive.html">Archive</a></span>
  </div>

  <section class="bento" aria-label="This edition’s stories">
    <article class="lead">
      <div class="thumb">{pic(lead["slug"], lead["alt"], "")}</div>
      <p class="kicker">{e(lead["category"])}{relchip(lead)}</p>
      <a class="hed" href="editions/{D.isoformat()}/{lead["slug"]}.html">{e(lead["headline"])}</a>
      <p class="standfirst">{e(lead["summary"])}</p>
    </article>

    <aside class="rail" aria-labelledby="rail-h">
      <h2 id="rail-h">Next 7 days</h2>
      <ul class="rail-list">
{rail}
      </ul>
      <p><a class="cta" href="next-7-days.html">Open the week →</a></p>
    </aside>

{cards}
  </section>

  <section class="deadlines" id="places" aria-labelledby="dead-h">
    <h2 id="dead-h">Standing deadlines</h2>
    <ul>
{deads}
    </ul>
  </section>
</main>
''' + foot(""))

# archive
eds = sorted((p for p in (ROOT / "editions").iterdir() if (p / "index.html").exists()), reverse=True)
lis = "\n".join(f'<li class="wk-item"><p class="wk-title"><a href="editions/{p.name}/">Edition · {longd(date.fromisoformat(p.name))}</a></p></li>' for p in eds)
(ROOT / "archive.html").write_text(head("Archive — TynePlaces", "Past TynePlaces editions. Stories are dated as published and are not updated.", "") + f'''<main class="doc">
  <section class="week">
    <h2>Archive</h2>
    <p class="wk-window muted">Past editions, newest first. Older stories are kept as published; dates and “upcoming” details in them refer to the day they ran.</p>
    <ul class="wk-list">
{lis}
    </ul>
  </section>
</main>
''' + foot(""))
print("built", len(stories), "stories;", len(eds), "editions in archive")
