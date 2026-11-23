#!/usr/bin/env python3
"""Build the About / documentation pages: about/*.html. Usage: build_about.py"""
import html, json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://anorthernman-developer.github.io/tyneplaces-site"
OUT = ROOT / "about"; OUT.mkdir(exist_ok=True)
e = lambda s: html.escape(str(s), quote=True)
MON = "January February March April May June July August September October November December".split()
DAYS = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()
longd = lambda d: f"{DAYS[d.weekday()]} {d.day} {MON[d.month-1]} {d.year}"
TODAY = date.today()
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=IBM+Plex+Sans:wght@400;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,700;1,8..60,400&display=swap">'
NAV = [("index.html", "About"), ("approach.html", "Approach"), ("cadence.html", "Cadence"), ("sources.html", "Sources"),
       ("pipeline.html", "Pipeline"), ("scoring.html", "Scoring"), ("fanzine.html", "Fanzine"),
       ("ideas.html", "Ideas"), ("editions.html", "Edition log")]

def page(fn, title, desc, body):
    sub = " · ".join(f'<a href="{f}">{t}</a>' if f != fn else f"<strong>{t}</strong>" for f, t in NAV)
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": desc,
          "url": f"{SITE}/about/{fn}", "inLanguage": "en-GB", "dateModified": TODAY.isoformat(),
          "isPartOf": {"@type": "WebSite", "name": "TynePlaces", "url": SITE + "/"}}
    doc = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)} — TynePlaces</title>
<meta name="description" content="{e(desc)}">
{FONTS}
<link rel="stylesheet" href="../tokens.css">
<link rel="stylesheet" href="../newspaper.css">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
</head>
<body>
<header class="nav-mast">
  <p class="mast-line">About TynePlaces · Out Wednesday and Saturday mornings · North of the Tyne</p>
  <a class="mast-name" href="../index.html">TynePlaces</a>
  <nav class="mast-nav" aria-label="Primary">
    <ul><li><a href="../index.html">Latest</a></li><li><a href="../next-7-days.html">Next 7 days</a></li><li><a href="../fanzine/">Fanzine</a></li><li><a href="../archive.html">Archive</a></li><li><a href="./">About</a></li></ul>
  </nav>
  <hr class="mast-rule" aria-hidden="true">
</header>
<main class="doc about-doc">
<p class="crumb">{sub}</p>
<h1>{e(title)}</h1>
{body}
<p class="note muted">Page updated {longd(TODAY)}.</p>
</main>
<footer class="foot-dense">
  <p>TynePlaces · twice-weekly local gazette for North Shields, Tynemouth, Cullercoats and Whitley Bay, out Wednesday and Saturday mornings. British English. Sourced and scored. <a href="../index.html">Latest</a> · <a href="../archive.html">Archive</a> · <a href="./">About</a> · <a href="scoring.html">How we score</a> · <a href="../brand.html">Brand</a>.</p>
</footer>
</body>
</html>
'''
    (OUT / fn).write_text(doc)

# ---------- edition log (generated from the editions folder) ----------
rows, total, scored_all = [], 0, []
for ed in sorted((ROOT / "editions").iterdir(), reverse=True):
    try: d = date.fromisoformat(ed.name)
    except ValueError: continue
    if not (ed / "stories.json").exists():
        rows.append(f'<tr><td><a href="../editions/{ed.name}/">{longd(d)}</a></td><td>launch edition</td><td>–</td><td>–</td></tr>'); continue
    st = json.loads((ed / "stories.json").read_text()); total += len(st)
    sc = json.loads((ed / "scores.json").read_text())["scores"] if (ed / "scores.json").exists() else []
    vals = [x["score"] for x in sc]; scored_all += vals
    avg = round(sum(vals) / len(vals)) if vals else "–"
    cats = sorted({s["category"] for s in st})
    rows.append(f'<tr><td><a href="../editions/{ed.name}/">{longd(d)}</a></td><td><a href="../editions/{ed.name}/{st[0]["slug"]}.html">{e(st[0]["headline"])}</a></td>'
                f'<td>{len(st)}</td><td>{avg}</td></tr>')
n_eds = len(rows)
avg_all = round(sum(scored_all) / len(scored_all)) if scored_all else "–"
bands = {b: sum(1 for v in scored_all if (v >= 80 if b == "A" else 65 <= v < 80 if b == "B" else 50 <= v < 65 if b == "C" else v < 50)) for b in "ABCD"}

page("editions.html", "Edition log", "Every TynePlaces edition so far, with its lead story, story count and average source reliability score.", f'''
<p class="standfirst">{n_eds} editions and {total} stories since 6 October 2026. Average source reliability across {len(scored_all)} scored stories: <strong>{avg_all}/100</strong> (A {bands["A"]} · B {bands["B"]} · C {bands["C"]} · D {bands["D"]}).</p>
<p>Until Tuesday 17 November 2026 TynePlaces came out every weekday morning; no editions went out between 18 and 24 November while the paper moved to its new schedule and host. From Wednesday 25 November it comes out on Wednesday and Saturday mornings. Editions from 10 to 17 November were written on time but only went live when the site moved to GitHub Pages on 23 November, because the old Netlify host had run out of build credit.</p>
<table><thead><tr><th>Edition</th><th>Lead story</th><th>Stories</th><th>Avg score</th></tr></thead><tbody>
{"".join(rows)}
</tbody></table>
<p>Machine-readable: each edition folder has <code>stories.json</code> (the copy, sources, keywords, hashtags) and <code>scores.json</code> (the reliability breakdown).</p>''')

# ---------- hub ----------
page("index.html", "About TynePlaces", "What TynePlaces is, how it is made, and where the working documents live.", '''
<p class="standfirst">TynePlaces is a small, independent, twice-weekly local paper for North Shields, Tynemouth, Cullercoats and Whitley Bay. It covers the rest of North Tyneside only when a borough story matters to the coast.</p>
<p>Every story names its sources, links to them, and now carries a source reliability score. Editions come out on <strong>Wednesday and Saturday mornings</strong>, with a weekly one-sheet fanzine, The Fold.</p>
<h2>The documents</h2>
<ul>
<li><a href="approach.html">Our approach</a>: the beat, the rules, and what goes into every story.</li>
<li><a href="cadence.html">Cadence</a>: why Wednesday and Saturday, and what each edition covers.</li>
<li><a href="sources.html">Sources</a>: where stories come from, including the search tools (Parallel, BeatAPI, Monid) and new ways to bring content in.</li>
<li><a href="pipeline.html">Pipeline</a>: the step-by-step process from research to a published edition.</li>
<li><a href="scoring.html">How we score reliability</a>: the 0 to 100 rubric and the JEV model.</li>
<li><a href="fanzine.html">The Fold</a>: the weekly foldable fanzine and how to print it.</li>
<li><a href="ideas.html">Ideas</a>: what we learned from LocalNews123 and other AI-assisted local newsrooms.</li>
<li><a href="editions.html">Edition log</a>: every edition and its average score.</li>
</ul>
<h2>Who it is for</h2>
<p>People who live on the North Tyneside coast, people thinking of moving here, and anyone who wants the planning lists, licence notices, council papers and local events in one sourced place.</p>
<p>The paper aims to pay its way: the target is at least £2,500 a year, through a newsletter first, then local sponsorship and listings. Nothing is paid for yet.</p>''')

# ---------- approach ----------
page("approach.html", "Our approach", "The TynePlaces beat, the editorial rules, and the metadata every story carries.", '''
<p class="standfirst">Write what the record shows, link to it, date it, and say plainly when we do not know.</p>
<h2>The beat</h2>
<ul>
<li><strong>Core patch:</strong> North Shields (including the Fish Quay, Meadow Well, Chirton, Preston and Royal Quays), Tynemouth, Cullercoats and Whitley Bay (including Monkseaton edges).</li>
<li><strong>Borough stories</strong> from North Tyneside Council, Northumbria Police, Nexus and the North East Combined Authority, only when they change something on the coast.</li>
<li><strong>Standing beats:</strong> planning applications and decisions, premises licences, council and committee meetings, roads and Metro, crime and courts, schools, coast and beaches, business openings and closures, sport, what's on, weather.</li>
</ul>
<h2>The rules</h2>
<ol>
<li><strong>No invented facts.</strong> Every claim comes from a source we opened. If two sources disagree, we say so and say which we think is right, and why.</li>
<li><strong>Link everything.</strong> Every story ends with a numbered source list. If a link dies, we keep the source title and remove the link rather than pointing readers at an error page.</li>
<li><strong>Date everything.</strong> Each story shows the source date and the date we checked it. Older editions stay as published, so "tonight" means the night it ran.</li>
<li><strong>Primary first.</strong> We prefer the council register, the planning portal, the licence notice or the police appeal over a report about them, and we say when a fact rests on one outlet or one social post.</li>
<li><strong>Corrections in the open.</strong> When we get something wrong, the next edition says what changed. For example, the 12 November edition corrected a consultation deadline against the council's own register.</li>
<li><strong>British English, plain words.</strong> Short sentences, named streets and places, no hype.</li>
<li><strong>We do not contact people on anyone's behalf</strong> or promise to "ask the council" unless someone has actually asked.</li>
<li><strong>Privacy.</strong> We do not name children in crime stories, and we keep private people out of copy unless they are speaking on the record.</li>
</ol>
<h2>What every story carries</h2>
<table><thead><tr><th>Field</th><th>What it is</th></tr></thead><tbody>
<tr><td>Category and place</td><td>For example "Council · Whitley Bay".</td></tr>
<tr><td>Headline and one-sentence summary</td><td>The summary is the standfirst and the meta description.</td></tr>
<tr><td>Body</td><td>Short paragraphs, bold run-in labels for each part of the story.</td></tr>
<tr><td>Sources</td><td>Numbered, linked, titled with the publisher and date.</td></tr>
<tr><td>Keywords and hashtags</td><td>For search and social sharing.</td></tr>
<tr><td>Reliability score</td><td>0 to 100 plus a band; see <a href="scoring.html">How we score</a>.</td></tr>
<tr><td>JSON-LD</td><td>A schema.org <code>NewsArticle</code> with the sources in <code>isBasedOn</code>, the score in <code>contentRating</code>, and a link to this page in <code>publishingPrinciples</code>.</td></tr>
<tr><td>Image</td><td>An illustrative image generated from the story's subject. It shows no real people and no readable signs, and it is never presented as a photograph of the event.</td></tr>
</tbody></table>
<h2>Standing pages</h2>
<p><a href="../next-7-days.html">Next 7 days</a> lists dated events, meetings and deadlines from each edition and primary sources, with past items removed every edition. The front page carries <strong>Standing deadlines</strong> such as consultation closing dates.</p>''')

# ---------- cadence ----------
page("cadence.html", "Cadence: Wednesday and Saturday mornings", "TynePlaces comes out twice a week from 25 November 2026. What each edition covers.", '''
<p class="standfirst">From Wednesday 25 November 2026, TynePlaces comes out on Wednesday and Saturday mornings instead of every weekday.</p>
<table><thead><tr><th>Edition</th><th>Covers</th><th>Leans towards</th></tr></thead><tbody>
<tr><td><strong>Wednesday</strong></td><td>Saturday to Tuesday</td><td>Weekend sport results, council and planning business from Monday and Tuesday, licence and consultation deadlines for the rest of the week, midweek events.</td></tr>
<tr><td><strong>Saturday</strong></td><td>Wednesday to Friday</td><td>The week's news round-up, weekend what's on, fixtures, weather, Next 7 days, and The Fold (the weekly fanzine).</td></tr>
</tbody></table>
<h2>Why twice a week</h2>
<ul>
<li>Each edition has more days of material, so fewer thin stories and more follow-ups that join the dots.</li>
<li>More time to check primary sources, which raises reliability scores.</li>
<li>Two fixed mornings are easier for readers (and a newsletter) to expect.</li>
</ul>
<h2>How the window is worked out</h2>
<p>The research and build scripts count back to the previous Wednesday or Saturday edition and cover every day after it, up to and including the edition morning. A Wednesday edition covers four days, a Saturday edition three. Breaking news between editions waits for the next edition unless it is urgent safety information.</p>
<h2>The weekly fanzine</h2>
<p><a href="fanzine.html">The Fold</a> is compiled from the week's two editions and published with the Saturday edition.</p>''')

# ---------- sources ----------
page("sources.html", "Sources and how we find stories", "The public records, outlets and search tools TynePlaces uses, and other ways to bring content in.", '''
<p class="standfirst">Most stories start in a public record. Search tools help us find them faster and spot what the records miss.</p>
<h2>Primary records we check every edition</h2>
<ul>
<li><strong>North Tyneside Council:</strong> news releases, the democracy site (meetings, agendas, minutes, Forward Plan), Have Your Say consultations.</li>
<li><strong>Planning:</strong> the council's Idox public access register, weekly lists and decisions.</li>
<li><strong>Licensing:</strong> premises licence notices on the Public Notice Portal and the council's licensing register.</li>
<li><strong>Northumbria Police</strong> appeals and updates, and the Police and Crime Commissioner.</li>
<li><strong>Transport:</strong> Nexus (Metro and Shields Ferry), Travel North East, National Highways.</li>
<li><strong>Weather and coast:</strong> the Met Office, Environment Agency flood warnings.</li>
<li><strong>Clubs, venues and charities</strong> speaking for themselves: Whitley Bay FC, North Shields FC, Whitley Warriors, the Playhouse, Tynemouth Priory and others.</li>
</ul>
<h2>Established outlets</h2>
<p>ChronicleLive (including Local Democracy Reporting Service copy), the Northumberland Gazette and News Guardian, BBC News, ITV Tyne Tees. We credit them by name and link to them.</p>
<h2>Search tools</h2>
<table><thead><tr><th>Tool</th><th>What we use it for</th><th>Cost</th></tr></thead><tbody>
<tr><td><strong>Parallel</strong> (search API)</td><td>The main sweep: one objective plus keyword queries per topic (news, planning, licensing, council, hidden stories, community, events, property, crime, transport, sport), limited to the days since the last edition.</td><td>Pay as you go on our existing account.</td></tr>
<tr><td><strong>BeatAPI</strong> web search</td><td>A second web and news index to catch stories Parallel misses.</td><td>$0.005 per search.</td></tr>
<tr><td><strong>BeatAPI</strong> social data</td><td>Reddit and X searches for local chatter: what people are asking about, complaints, recommendations. Leads only, never a sole source.</td><td>$0.003 per search.</td></tr>
<tr><td><strong>BeatAPI JEV 1.14</strong></td><td>Two judgement questions per story for the <a href="scoring.html">reliability score</a>.</td><td>About $0.00005 per story.</td></tr>
<tr><td><strong>Monid</strong> (TinyFish free search)</td><td>A free news search with publisher and date, run by the assistant during research. Monid also lists paid endpoints for public Facebook groups and pages, useful for community groups, but we only use the free tier unless spending is approved.</td><td>Free tier: $0.</td></tr>
</tbody></table>
<p>Search results are leads. A story only runs once we have opened the underlying source.</p>
<h2>Other ways to bring content in</h2>
<p>None of these cost money. Each one is a proposal until it is switched on.</p>
<ol>
<li><strong>Reader tip-off form</strong> on the site (a free form service such as Tally or a Google Form), plus a "Got a story?" line in every edition and in The Fold.</li>
<li><strong>Council RSS and email alerts:</strong> the democracy site's meeting feeds, council news, and the planning portal's saved-search email alerts for the NE25, NE26, NE29 and NE30 postcodes.</li>
<li><strong>Planning data:</strong> the weekly list of new applications and decisions, turned into a "This week's planning" table with reference numbers, plus planning.data.gov.uk for conservation areas and listed buildings.</li>
<li><strong>Licensing notices:</strong> Public Notice Portal searches for North Tyneside every edition.</li>
<li><strong>Police data:</strong> data.police.uk street-level crime by neighbourhood (monthly), and Northumbria Police neighbourhood team updates.</li>
<li><strong>Food hygiene ratings:</strong> the Food Standards Agency open data for new and changed ratings on the coast.</li>
<li><strong>Companies House:</strong> new companies registered at coast addresses, and dissolutions, as leads on openings and closures.</li>
<li><strong>Land Registry Price Paid data and ONS rents:</strong> a monthly "what homes sold for" and rents column.</li>
<li><strong>Environment Agency:</strong> bathing water quality for Tynemouth Longsands, King Edward's Bay, Cullercoats and Whitley Bay in season, flood alerts year round.</li>
<li><strong>Met Office and tide tables</strong> for a coast-specific weather and tides box.</li>
<li><strong>Ofsted and DfE school data</strong> for inspection results and school changes.</li>
<li><strong>Parliament and council voting records:</strong> what the local MPs and ward councillors said and voted.</li>
<li><strong>What's on calendars:</strong> venue and club fixture lists (Playhouse, Exchange, Crescent Club, Spanish City, Hillheads, Whitley Bay Ice Rink), library events, church and community centre noticeboards.</li>
<li><strong>Community groups:</strong> a list of public Facebook groups and pages for the coast, read by a person for leads (or via Monid's paid endpoints if approved).</li>
<li><strong>Freedom of Information disclosure logs:</strong> already-published FOI answers from the council and police. No new requests are sent without approval.</li>
<li><strong>Your own photos and walks:</strong> a weekly "seen on the coast" item from the editor, clearly labelled as our own observation.</li>
</ol>''')

# ---------- pipeline ----------
page("pipeline.html", "The pipeline", "How a TynePlaces edition is researched, written, scored, built and published.", '''
<p class="standfirst">An assistant does the legwork on edition mornings. Every step leaves a file behind so it can be checked.</p>
<ol>
<li><strong>Work out the window.</strong> The days since the previous Wednesday or Saturday edition (see <a href="cadence.html">Cadence</a>).</li>
<li><strong>Research sweep.</strong> <code>scripts/research.py DATE</code> runs Parallel (11 topics) and BeatAPI (web, Reddit and X) searches and saves the raw results under <code>research/DATE/</code> with a manifest. The assistant also runs the free Monid news search and opens the primary records listed on <a href="sources.html">Sources</a>.</li>
<li><strong>Verify.</strong> Each candidate story is checked against its primary source. Conflicts are noted in the copy. Anything resting on one social post is labelled as such or dropped.</li>
<li><strong>Write.</strong> Stories go into <code>editions/DATE/stories.json</code>: slug, category, place, source date, headline, one-sentence summary, body, sources, keywords, hashtags, image prompt and alt text.</li>
<li><strong>Images.</strong> <code>scripts/gen_story_images.py</code> makes an illustrative image for each story.</li>
<li><strong>Score.</strong> <code>scripts/score_sources.py DATE</code> works out each story's <a href="scoring.html">reliability score</a> and writes <code>scores.json</code>.</li>
<li><strong>Next 7 days.</strong> <code>next-7-days.json</code> is refreshed: past items out, new dated items in, every link checked.</li>
<li><strong>Build.</strong> <code>scripts/build_edition.py DATE</code> writes the story pages, the edition index, the front page, Next 7 days and the archive. <code>scripts/build_about.py</code> refreshes these pages and the edition log.</li>
<li><strong>Fanzine (Saturdays).</strong> <code>scripts/build_fanzine.py START END</code> compiles The Fold as print-ready HTML and PDF.</li>
<li><strong>Publish.</strong> A normal <code>git push</code> to the public site repository; GitHub Pages serves it within a minute or two. The assistant then checks that the front page and a new story return HTTP 200.</li>
<li><strong>Report.</strong> A short summary goes to the editor: the stories, anything flagged for a decision, and links.</li>
</ol>
<h2>Where things live</h2>
<ul>
<li>Public site: <a href="https://github.com/anorthernman-developer/tyneplaces-site">github.com/anorthernman-developer/tyneplaces-site</a>, served at <a href="''' + SITE + '''/">''' + SITE.replace("https://", "") + '''</a>.</li>
<li>Working repository (private): github.com/anorthernman-developer/tyneplaces.</li>
<li>Keys for Parallel and BeatAPI are held as environment secrets on the assistant's machine. They are never printed, committed or put in a URL.</li>
</ul>''')

# ---------- scoring ----------
latest = max((p for p in (ROOT / "editions").iterdir() if (p / "scores.json").exists()), key=lambda p: p.name, default=None)
ex_rows = ""
if latest:
    st = {s["slug"]: s for s in json.loads((latest / "stories.json").read_text())}
    for x in json.loads((latest / "scores.json").read_text())["scores"]:
        p = x["parts"]; j = x.get("jev")
        ex_rows += (f'<tr><td><a href="../editions/{latest.name}/{x["slug"]}.html">{e(st[x["slug"]]["headline"])}</a></td>'
                    f'<td>{p["type_points"]}</td><td>{p["corroboration_points"]}</td><td>{p["recency_points"]}</td>'
                    f'<td>{p.get("directness_points", "–")}</td><td>{p.get("overall_points", "–")}</td>'
                    f'<td><strong>{x["score"]}</strong> {x["band"]}</td></tr>')
page("scoring.html", "How we score source reliability", "The TynePlaces 0 to 100 source reliability rubric, its bands, and how the JEV model is used.", f'''
<p class="standfirst">Every story gets a score out of 100 for how well its sources hold it up. It measures the sourcing, not how important or how welcome the news is.</p>
<h2>The rubric</h2>
<table><thead><tr><th>Part</th><th>Points</th><th>How it is worked out</th></tr></thead><tbody>
<tr><td>Source type</td><td>35</td><td>The strongest source cited: official or primary record (council, police, courts, Parliament, Met Office, Nexus, public notices) 35 · an organisation speaking for itself (club, venue, charity, business) 28 · established news outlet 26 · secondary or listing site (aggregators, hyperlocal round-up sites, event listings) 15 · social media only 6.</td></tr>
<tr><td>Corroboration</td><td>20</td><td>Independent publishers, not counting social media: 1 = 6 · 2 = 12 · 3 = 16 · 4 or more = 20. Two pages from the same publisher (say bbc.co.uk and bbc.com) count once.</td></tr>
<tr><td>Recency</td><td>15</td><td>Days from the source date to the edition: 0 to 2 = 15 · 3 to 7 = 11 · 8 to 30 = 6 · older = 3. History and place features score lower here by design.</td></tr>
<tr><td>Directness (JEV)</td><td>15</td><td>The JEV model reads the story and its source list and places it on a ten-step scale from "claims unsupported or rumour" to "every claim directly from primary documents or on-record statements".</td></tr>
<tr><td>Overall reliability (JEV)</td><td>15</td><td>A second JEV judgement, on a ten-step scale from "very poor" to "exemplary", of the sourcing as a whole.</td></tr>
</tbody></table>
<h2>Bands</h2>
<ul>
<li><strong>A · Strong (80 to 100):</strong> primary records, several independent publishers, fresh.</li>
<li><strong>B · Good (65 to 79):</strong> solid, but leaning on one outlet or an organisation's own word.</li>
<li><strong>C · Fair (50 to 64):</strong> thin or older sourcing; read the sources.</li>
<li><strong>D · Thin (under 50):</strong> rests on social media or a single secondary source; treat with care.</li>
</ul>
<h2>What JEV is</h2>
<p>We were asked to score stories "using Jev". JEV 1.14 is a decision model available through BeatAPI (catalogue reference <code>model:jev-1.14</code>). It does not write text: you give it a state (here, the story and its sources) and typed questions, and it returns calibrated answers with probabilities. We ask it two "score" questions, directness and overall reliability, each on a ten-label scale, and convert its continuous answer (0 to 9) into points out of 15. The other 70 points come from fixed rules, so the score is explainable and repeatable, and JEV adds a judgement the rules cannot make: whether the copy actually says what the sources say.</p>
<p>If JEV cannot be reached after three tries, both JEV parts get half marks (7.5 each) and the story's data says so (<code>"jev": null</code>). The full breakdown for every story is in <code>editions/DATE/scores.json</code>, and each article's JSON-LD carries the score as a schema.org <code>Rating</code> in <code>contentRating</code>.</p>
<h2>Limits</h2>
<ul>
<li>The score rewards sourcing, so a well-sourced minor story can outscore an important story that rests on one report.</li>
<li>Domain classes are a maintained list in <code>scripts/score_sources.py</code>; a new site defaults to "organisation speaking for itself" until it is classified.</li>
<li>JEV answers vary slightly between runs; we keep the first answer for each story so scores do not drift.</li>
</ul>
<h2>Example: the latest edition</h2>
<table><thead><tr><th>Story</th><th>Type /35</th><th>Corr. /20</th><th>Recency /15</th><th>Direct. /15</th><th>Overall /15</th><th>Score</th></tr></thead><tbody>
{ex_rows}
</tbody></table>''')

# ---------- fanzine ----------
zines = sorted((ROOT / "fanzine").glob("20*.html"), reverse=True)
zl = "".join(f'<li><a href="../fanzine/{z.name}">Issue for the week to {longd(date.fromisoformat(z.stem))}</a> · <a href="../fanzine/tyneplaces-fanzine-{z.stem}.pdf">PDF</a></li>' for z in zines)
page("fanzine.html", "The Fold: the weekly fanzine", "The TynePlaces weekly one-page foldable fanzine: what is in it and how to print and fold it.", f'''
<p class="standfirst">The Fold is the week's best-sourced stories on one sheet of A4 that folds into an eight-page pocket zine. It comes out with the Saturday edition.</p>
<h2>Issues</h2>
<ul>{zl or "<li>None yet.</li>"}</ul>
<h2>What is on each page</h2>
<ol>
<li>Front cover: masthead, dates, the lead story's image and headline.</li>
<li>The lead story in more depth, with its score and source count.</li>
<li>to 5. The six highest-scoring news stories of the week, two per page, each with its score badge.</li>
<li value="6">In brief: the rest of the week's stories, one line each.</li>
<li>Coming up: dated events and deadlines.</li>
<li>Back cover: how we score, the band key, the issue's average score, and a QR code to the site.</li>
</ol>
<h2>How to print and fold it</h2>
<ol>
<li>Print the PDF on one sheet of A4, landscape, single-sided, at 100% (turn off "fit to page"). The top row is meant to be upside down.</li>
<li>Fold the sheet in half along the long edge (top to bottom), crease, and open it again.</li>
<li>Fold it in half the other way (left to right), crease, and open again. Then fold each side in to the centre crease so you have eight panels, and open flat.</li>
<li>Fold in half along the long edge again. Cut along the centre crease from the folded edge to the middle, through the two middle panels only.</li>
<li>Open it out, fold along the long edge, and push the ends together so the cut opens into a diamond and then flattens into a booklet.</li>
<li>Fold the pages round so the front cover is on the outside. Done.</li>
</ol>
<p>Imposition, for anyone making their own: top row (upside down) pages 5, 4, 3, 2; bottom row pages 6, 7, back cover, front cover.</p>
<p>Built by <code>scripts/build_fanzine.py START END</code>, which picks the lead story from the last edition and the six highest-scoring news stories from the range, keeping only the latest version of a running story.</p>''')

# ---------- ideas ----------
page("ideas.html", "Ideas from LocalNews123 and others", "What LocalNews123.ai and similar AI-assisted local newsrooms do, and what TynePlaces could take from them.", '''
<p class="standfirst">LocalNews123.ai is in invite-only private beta, so there is not much to see yet. Its public page, checked on 23 November 2026, is a single landing page. Here is what it says and what we can learn from it and from similar projects.</p>
<h2>What LocalNews123 says it does</h2>
<p>From <a href="https://localnews123.ai/">localnews123.ai</a> (made in Tucson, Arizona; "coming soon · now in private beta"):</p>
<ul>
<li>"Type in your town": it sets up a local newsroom for a named place.</li>
<li>It finds and verifies the community's official sources.</li>
<li>It monitors them "around the clock".</li>
<li>It drafts a cited daily edition that a human reviews and publishes: "You're the publisher. It's your newsroom."</li>
</ul>
<p>There are no public example sites, prices or feature pages yet; every other path on the domain returns the same landing page.</p>
<h2>Similar projects worth watching</h2>
<ul>
<li><a href="https://www.newshound.news/">Newshound</a>: AI-built town sites with a daily front page linking to original sources and a free weekly email. Readers can request a town and become "Founding Member #1"; self-serve build is <a href="https://www.newshound.news/start">$4.99 a month</a>.</li>
<li><a href="https://nanomedia.org/">Nano Media</a>: a Massachusetts nonprofit that monitors meetings, public records, local websites and community feeds, then transcribes, summarises and fact-checks, with live sites for Arlington, MA and Bucksport, ME.</li>
<li><a href="https://www.lenfestinstitute.org/solutions-resources/philadelphia-inquirer-scrape-ai-hyperlocal-news">The Philadelphia Inquirer's Scrape</a> (Lenfest Institute case study, 30 September 2026): an AI tool that surfaces leads for hyperlocal newsletters from municipal meetings, school calendars and Facebook pages.</li>
</ul>
<h2>Ideas for TynePlaces</h2>
<h3>Features and formats</h3>
<ol>
<li><strong>Source registry page.</strong> Publish the verified list of official sources we monitor for each place (council feeds, planning, licensing, police, clubs, venues), as LocalNews123 promises to build. It shows readers our working and invites them to suggest missing ones.</li>
<li><strong>Always-on monitoring between editions.</strong> A light check of the planning register, licence notices and council agendas on non-edition days, filed as "watch list" items so Wednesday and Saturday editions start with leads ready.</li>
<li><strong>Weekly email first, site second.</strong> Newshound leads with a free weekly email. Our Saturday edition plus The Fold is the natural newsletter; it matches the newsletter we already chose as the first growth channel.</li>
<li><strong>Meeting summaries.</strong> Like Nano Media, turn council and committee papers (and recordings where published) into short "what was decided" notes.</li>
<li><strong>Planning and licensing tables.</strong> A standing table of new applications by street, with reference numbers and comment deadlines.</li>
<li><strong>Per-place pages.</strong> North Shields, Tynemouth, Cullercoats and Whitley Bay landing pages that collect every story and deadline for that place.</li>
</ol>
<h3>Monetisation</h3>
<ol>
<li><strong>Founding members.</strong> Borrow Newshound's "Founding Member" idea: a small voluntary monthly supporter tier once the newsletter has readers.</li>
<li><strong>Local sponsor slot</strong> in the newsletter and on The Fold's back cover (one sponsor a week, clearly labelled).</li>
<li><strong>Paid event listings</strong> for venues, with free listings kept for community groups and charities.</li>
<li><strong>Printed Fold</strong> left in cafés and shops that sponsor it.</li>
</ol>
<h3>Automation</h3>
<ol>
<li><strong>Human-in-the-loop publishing</strong>, as LocalNews123 stresses: the assistant drafts, the editor approves anything sensitive.</li>
<li><strong>Lead scoring</strong> before writing, not just reliability after: use JEV to rank research results by local relevance and newsworthiness.</li>
<li><strong>Dead-link and stale-date checks</strong> on every build (we already do this for Next 7 days).</li>
</ol>''')
print("about pages:", ", ".join(f for f, _ in NAV))
