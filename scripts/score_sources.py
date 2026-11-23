#!/usr/bin/env python3
"""Source reliability score for every story in an edition (0-100 plus a band).

Rubric (documented at about/scoring.html):
  Source type      35  best source: official/primary 35, organisation's own site 28,
                       established outlet 26, secondary/aggregator 15, social only 6
  Corroboration    20  independent publishers: 1 = 6, 2 = 12, 3 = 16, 4+ = 20 (social-only capped at 6)
  Recency          15  source date vs edition date: 0-2 days 15, 3-7 days 11, 8-30 days 6, older 3
  Directness (JEV) 15  BeatAPI JEV 1.14 'score' question: how directly the cited sources support the claims
  Overall (JEV)    15  BeatAPI JEV 1.14 'score' question: overall reliability of the sourcing
Bands: A Strong 80+, B Good 65-79, C Fair 50-64, D Thin under 50.
If JEV is unavailable after three tries, both JEV parts get half marks (7.5) and 'jev' is null.

Usage: score_sources.py YYYY-MM-DD [--no-jev] [--fresh] [--per-story]
  Default: one JEV call per edition (a question pair per story); --per-story makes one call per story.
   (reuses earlier JEV answers unless --fresh)   -> editions/YYYY-MM-DD/scores.json
The BeatAPI key is read from BEATAPI_API_KEY and never printed.
"""
import json, os, re, sys, time, urllib.error, urllib.request
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]

OFFICIAL = ("gov.uk", "police.uk", "parliament.uk", "nhs.uk", "nexus.org.uk", "bankofengland.co.uk",
            "nomisweb.co.uk", "northeast-ca.gov.uk", "twfire.gov.uk", "metoffice.gov.uk", "ons.gov.uk",
            "legislation.gov.uk", "english-heritage.org.uk", "thefa.com", "northernfootballleague.org",
            "publicnoticeportal.uk", "childrenscommissioner.gov.uk", "ncl.ac.uk", "frontiersin.org")
ESTABLISHED = ("bbc.com", "chroniclelive.co.uk", "northumberlandgazette.co.uk", "shieldsgazette.com",
               "newcastlejournal.com", "itv.com", "theguardian.com", "independent.co.uk", "reuters.com",
               "thenorthernecho.co.uk", "placenortheast.co.uk", "insidermedia.com", "express.co.uk",
               "mirror.co.uk", "musicweek.com", "moneysavingexpert.com", "mortgagestrategy.co.uk",
               "news.pollstar.com", "newsguardian.co.uk")
SOCIAL = ("facebook.com", "instagram.com", "x.com", "twitter.com", "tiktok.com", "reddit.com",
          "youtube.com", "threads.net", "nextdoor.co.uk", "towncrierapp.uk")
SECONDARY = ("whitleybaynews.co.uk", "whitleybay.live", "tynemouth.live", "northshields.live", "blyth.live",
             "eventslist.co.uk", "ents24.com", "footballwebpages.co.uk", "britbrief.co.uk", "aol.com",
             "planningsignal.co.uk", "planninggeek.co.uk", "docs.planning.org.uk", "opencouncil.network",
             "primelocation.com", "rightmove.co.uk", "highlifenorth.com", "gonortheast.co.uk",
             "ilovenorthshields.com", "cumbriacrack.com", "macronotebook.com", "newcastletimes.co.uk",
             "riverlevels.uk", "lincolnshireworld.com", "hospitalityandcateringnews.com", "yahoo.com",
             "modernlender.co.uk", "global.morningstar.com", "railadvent.co.uk", "co-curate.ncl.ac.uk")
ALIAS = {"bbc.co.uk": "bbc.com", "the-independent.com": "independent.co.uk", "twitter.com": "x.com"}
TYPE_POINTS = {"official": 35, "organisation": 28, "established": 26, "secondary": 15, "social": 6}
TYPE_LABEL = {"official": "official or primary record", "organisation": "organisation's own statement",
              "established": "established news outlet", "secondary": "secondary or listing site",
              "social": "social media only"}

def host(u):
    return urlparse(u).netloc.lower().removeprefix("www.")

def publisher(u):
    h = host(u); parts = h.split(".")
    n = 3 if re.search(r"\.(co|gov|org|ac|police|nhs|ltd|me)\.uk$", h) else 2
    p = ".".join(parts[-n:])
    return ALIAS.get(p, p)

def match(h, lst):
    return any(h == d or h.endswith("." + d) for d in lst)

def classify(u):
    h = host(u)
    if match(h, SECONDARY): return "secondary"   # checked first: co-curate.ncl.ac.uk etc.
    if match(h, SOCIAL): return "social"
    if match(h, OFFICIAL): return "official"
    if match(h, ESTABLISHED) or h.endswith("bbc.co.uk"): return "established"
    return "organisation"                         # clubs, venues, charities, businesses speaking for themselves

def rules(story, ed):
    srcs = [s[0] for s in story["sources"]]
    types = [classify(u) for u in srcs]
    best = max(types, key=lambda t: TYPE_POINTS[t]) if types else "social"
    pubs = {publisher(u) for u in srcs}
    nonsocial = {publisher(u) for u, t in zip(srcs, types) if t != "social"}
    k = len(nonsocial) if nonsocial else 1
    corr = {0: 0, 1: 6, 2: 12, 3: 16}.get(k, 20)
    if not nonsocial: corr = min(corr, 6)
    age = (ed - date.fromisoformat(story["date"])).days
    rec = 15 if age <= 2 else 11 if age <= 7 else 6 if age <= 30 else 3
    return {"type": best, "type_label": TYPE_LABEL[best], "type_points": TYPE_POINTS[best],
            "publishers": sorted(pubs), "independent_publishers": k, "corroboration_points": corr,
            "source_age_days": age, "recency_points": rec,
            "source_types": dict(zip(srcs, types))}

SCALE_DIRECT = ["Claims unsupported or rumour", "Mostly unattributed", "Relies on one second-hand report",
    "Second-hand reports, some attribution", "Reported by outlets, claims attributed",
    "Outlet reports quoting named officials or documents", "Mix of outlet reports and primary documents",
    "Key claims checked against primary documents", "Nearly all claims from primary documents or on-record statements",
    "Every claim directly from primary documents or on-record statements"]
SCALE_OVERALL = ["Very poor", "Poor", "Weak", "Below average", "Average", "Fair", "Good", "Very good", "Excellent", "Exemplary"]

def jev(story, ed):
    key = os.environ.get("BEATAPI_API_KEY")
    if not key: return None
    state = {"edition_date": ed.isoformat(), "headline": story["headline"], "summary": story["summary"],
             "source_date": story["date"], "body": [re.sub("<[^>]+>", "", p) for p in story["body"]],
             "sources": [{"url": s[0], "title": s[1]} for s in story["sources"]]}
    body = {"model": "jev-1.14", "state": state, "questions": {
        "directness": {"type": "score", "instructions": "How directly do the cited sources support the article's factual claims?", "criteria": SCALE_DIRECT},
        "reliability": {"type": "score", "instructions": "Overall reliability of the sourcing for a local news article", "criteria": SCALE_OVERALL}}}
    req = urllib.request.Request("https://api.beatapi.io/v1/systemone", data=json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    for attempt in range(5):
      time.sleep(1.5)                       # stay under the rate limit
      try:
        r = json.loads(urllib.request.urlopen(req, timeout=25).read())
        a = r["answers"]
        return {"model": "jev-1.14", "directness": round(a["directness"]["score"], 2),
                "reliability": round(a["reliability"]["score"], 2),
                "confidence": round(min(a["directness"].get("confidence", 0), a["reliability"].get("confidence", 0)), 2),
                "input_tokens": r.get("usage", {}).get("input_tokens"), "task": r.get("id")}
      except urllib.error.HTTPError as ex:
        wait = int(ex.headers.get("Retry-After") or 15) if ex.code == 429 else 3
        print(f"  JEV attempt {attempt + 1} failed: HTTP {ex.code}; waiting {wait}s", file=sys.stderr)
        time.sleep(min(wait, 60))
      except Exception as ex:
        print(f"  JEV attempt {attempt + 1} failed:", str(ex)[:120], file=sys.stderr)
    return None

def jev_batch(stories, ed):
    """One JEV call per edition: the state holds every story, with a directness and a reliability
    question per story. Used for whole editions to stay inside BeatAPI's rate limit."""
    key = os.environ.get("BEATAPI_API_KEY")
    if not key or not stories: return {}
    items, budget = [], 90000                     # ~22k tokens of story text, inside the 32k context
    per = budget // len(stories)
    for i, st in enumerate(stories, 1):
        body = " ".join(re.sub("<[^>]+>", "", p) for p in st["body"])[: max(600, per - 600)]
        items.append({"id": f"s{i}", "headline": st["headline"], "summary": st["summary"], "source_date": st["source_date"] if "source_date" in st else st["date"],
                      "body": body, "sources": [{"url": x[0], "title": x[1]} for x in st["sources"]]})
    qs = {}
    for it in items:
        qs[it["id"] + "_directness"] = {"type": "score", "instructions": f"Story {it['id']} only: how directly do its cited sources support its factual claims?", "criteria": SCALE_DIRECT}
        qs[it["id"] + "_reliability"] = {"type": "score", "instructions": f"Story {it['id']} only: overall reliability of its sourcing for a local news article", "criteria": SCALE_OVERALL}
    body = {"model": "jev-1.14", "state": {"edition_date": ed.isoformat(), "stories": items}, "questions": qs}
    req = urllib.request.Request("https://api.beatapi.io/v1/systemone", data=json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    for attempt in range(5):
        time.sleep(1.5)
        try:
            r = json.loads(urllib.request.urlopen(req, timeout=90).read())
            a = r["answers"]; out = {}
            for i, st in enumerate(stories, 1):
                d, q = a.get(f"s{i}_directness"), a.get(f"s{i}_reliability")
                if d and q:
                    out[st["slug"]] = {"model": "jev-1.14", "mode": "edition batch", "directness": round(d["score"], 2),
                        "reliability": round(q["score"], 2), "confidence": round(min(d.get("confidence", 0), q.get("confidence", 0)), 2),
                        "task": r.get("id")}
            return out
        except urllib.error.HTTPError as ex:
            wait = int(ex.headers.get("Retry-After") or 15) if ex.code == 429 else 3
            print(f"  JEV batch attempt {attempt + 1} failed: HTTP {ex.code}; waiting {wait}s", file=sys.stderr)
            time.sleep(min(wait, 60))
        except Exception as ex:
            print(f"  JEV batch attempt {attempt + 1} failed:", str(ex)[:120], file=sys.stderr)
    return {}

def band(n):
    return ("A", "Strong") if n >= 80 else ("B", "Good") if n >= 65 else ("C", "Fair") if n >= 50 else ("D", "Thin")

def score(story, ed, use_jev=True, cached=None):
    r = rules(story, ed)
    base = r["type_points"] + r["corroboration_points"] + r["recency_points"]
    j = cached or (jev(story, ed) if use_jev else None)
    if j:
        r["directness_points"] = round(j["directness"] / 9 * 15, 1)
        r["overall_points"] = round(j["reliability"] / 9 * 15, 1)
        total = round(base + r["directness_points"] + r["overall_points"])
    else:                                   # JEV unavailable: half marks on both JEV parts, flagged
        r["directness_points"] = r["overall_points"] = 7.5
        r["jev_missing"] = True
        total = round(base + 15)
    b, label = band(total)
    return {"slug": story["slug"], "score": total, "band": b, "band_label": label, "jev": j, "parts": r}

if __name__ == "__main__":
    ed = date.fromisoformat(sys.argv[1])
    stories = json.loads((ROOT / "editions" / ed.isoformat() / "stories.json").read_text())
    prev = ROOT / "editions" / ed.isoformat() / "scores.json"
    cache = {} if "--fresh" in sys.argv or not prev.exists() else \
        {x["slug"]: x["jev"] for x in json.loads(prev.read_text())["scores"] if x.get("jev")}
    todo = [s for s in stories if s["slug"] not in cache]
    if todo and "--no-jev" not in sys.argv and "--per-story" not in sys.argv:
        cache.update(jev_batch(todo, ed))
    out = {"edition": ed.isoformat(), "rubric": "https://anorthernman-developer.github.io/tyneplaces-site/about/scoring.html",
           "scores": [score(s, ed, "--no-jev" not in sys.argv, cache.get(s["slug"])) for s in stories]}
    (ROOT / "editions" / ed.isoformat() / "scores.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    for s in out["scores"]:
        print(f"{s['score']:3} {s['band']} {s['slug'][:70]}")
