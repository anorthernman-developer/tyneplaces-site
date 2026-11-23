#!/usr/bin/env python3
"""TynePlaces research sweep for one edition.

Covers every day since the previous edition (editions run Wednesday and Saturday
mornings). Runs Parallel searches (parallel-cli) and BeatAPI searches (web, Reddit,
X). Monid is an MCP connector, so the agent runs it separately (see docs/sources).
Keys come from the environment (PARALLEL_API_KEY, BEATAPI_API_KEY) and are never
printed or written to disk.

Usage: research.py YYYY-MM-DD [--only parallel|beatapi] [--quick]
Output: research/YYYY-MM-DD/<source>-<topic>.json plus manifest.json
"""
import json, os, subprocess, sys, uuid, urllib.request
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = date.fromisoformat(sys.argv[1])
ONLY = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
QUICK = "--quick" in sys.argv
OUT = ROOT / "research" / D.isoformat()
OUT.mkdir(parents=True, exist_ok=True)

def previous_edition(d):
    """Wed edition covers Sat-Tue; Sat edition covers Wed-Fri. Return the day after the last edition."""
    back = {2: 4, 5: 3}.get(d.weekday())          # Wed=2 -> previous Sat; Sat=5 -> previous Wed
    if back is None:                                 # off-cycle run: look back to the last Wed/Sat
        back = next(k for k in range(1, 8) if (d - timedelta(days=k)).weekday() in (2, 5))
    return d - timedelta(days=back)

SINCE = previous_edition(D)
AREA = "North Shields, Tynemouth, Cullercoats, Whitley Bay (North Tyneside)"

# topic -> (objective, keyword queries)
TOPICS = {
  "news":       (f"Local news stories published since {SINCE} about {AREA}", ["North Shields news", "Whitley Bay news", "Tynemouth news", "Cullercoats"]),
  "planning":   (f"New planning applications, decisions and appeals lodged since {SINCE} in {AREA}, with reference numbers", ["North Tyneside planning application", "Whitley Bay planning", "North Shields flats plan"]),
  "licensing":  (f"Premises licence applications, reviews and variations in {AREA} since {SINCE}", ["North Tyneside licensing application", "premises licence Whitley Bay", "licence review North Shields"]),
  "council":    (f"North Tyneside Council decisions, cabinet, committee meetings and consultations relevant to the coast since {SINCE}", ["North Tyneside Council cabinet", "North Tyneside consultation"]),
  "hidden":     (f"Lesser-known local stories in {AREA}: new businesses opening or closing, heritage, unusual finds, local people, volunteers, awards", ["opens North Shields", "closes Whitley Bay", "Tynemouth volunteers award"]),
  "community":  (f"Community groups, charities, churches, schools and clubs in {AREA}: appeals, fundraisers, meetings, news", ["North Shields community group", "Whitley Bay charity fundraiser", "Cullercoats community"]),
  "events":     (f"Events in the next 10 days from {D} in {AREA}: markets, gigs, theatre, sport, talks, family activities, with dates and prices", ["Whitley Bay what's on", "Tynemouth events", "North Shields events"]),
  "property":   (f"Property, housing and regeneration news in {AREA} since {SINCE}: new homes, rents, sales, development sites", ["North Shields housing development", "Whitley Bay property", "Tynemouth homes"]),
  "crime":      (f"Police, court and safety news for {AREA} since {SINCE}", ["Northumbria Police North Shields", "Whitley Bay court"]),
  "transport":  (f"Metro, buses, roads and ferry disruption or changes affecting {AREA} since {SINCE}", ["Tyne and Wear Metro coast", "North Shields ferry", "A1058 roadworks"]),
  "sport":      (f"Results and fixtures for Whitley Bay FC, North Shields FC, Whitley Warriors and other coast clubs since {SINCE}", ["Whitley Bay FC", "North Shields FC", "Whitley Warriors"]),
}
if QUICK:
    TOPICS = {k: TOPICS[k] for k in ("news", "planning", "hidden")}

manifest = {"edition": D.isoformat(), "since": SINCE.isoformat(), "runs": []}

def log(source, topic, ok, path=None, note=""):
    manifest["runs"].append({"source": source, "topic": topic, "ok": ok, "file": path, "note": note})
    print(f"{source:8} {topic:10} {'ok' if ok else 'FAIL'} {note}")

def run_parallel():
    for t, (obj, qs) in TOPICS.items():
        out = OUT / f"parallel-{t}.json"
        cmd = ["parallel-cli", "search", obj, "--json", "--max-results", "10",
               "--excerpt-max-chars-total", "20000", "--after-date", SINCE.isoformat(), "-o", str(out)]
        for q in qs: cmd += ["-q", q]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        try:
            n = len(json.loads(out.read_text()).get("results", []))
            log("parallel", t, r.returncode == 0 and n > 0, out.name, f"{n} results")
        except Exception as ex:
            log("parallel", t, False, None, (r.stderr or str(ex))[:160])

def beat(path, body):
    key = os.environ.get("BEATAPI_API_KEY")
    if not key: raise RuntimeError("BEATAPI_API_KEY not set")
    req = urllib.request.Request("https://api.beatapi.io" + path, data=json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json",
                 "Idempotency-Key": str(uuid.uuid4())})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read())

BEAT_JOBS = {
  # web/news search ($0.005 each)
  "web-news":    ("/v1/web/search", {"query": f"North Shields OR Tynemouth OR Whitley Bay OR Cullercoats news since {SINCE}", "max_results": 10, "country": "gb", "language": "en"}),
  "web-hidden":  ("/v1/web/search", {"query": "Whitley Bay Tynemouth North Shields new shop opening closing community appeal", "max_results": 10, "country": "gb", "language": "en"}),
  # social chatter ($0.003 each)
  "reddit":      ("/v1/social-data/call", {"action": "reddit.app.fetch_dynamic_search", "params": {"query": "North Shields OR Whitley Bay OR Tynemouth"}}),
  "x":           ("/v1/social-data/call", {"action": "twitter.web.fetch_search_timeline", "params": {"keyword": "\"Whitley Bay\" OR \"North Shields\" OR Tynemouth", "search_type": "Latest"}}),
}
if QUICK:
    BEAT_JOBS = {k: BEAT_JOBS[k] for k in ("web-news", "reddit")}

def run_beatapi():
    for t, (path, body) in BEAT_JOBS.items():
        out = OUT / f"beatapi-{t}.json"
        try:
            res = beat(path, body)
            out.write_text(json.dumps(res, ensure_ascii=False, indent=1))
            log("beatapi", t, True, out.name, f"{len(json.dumps(res))//1024} KB")
        except urllib.error.HTTPError as ex:
            log("beatapi", t, False, None, f"HTTP {ex.code} {ex.read()[:160]!r}")
        except Exception as ex:
            log("beatapi", t, False, None, str(ex)[:160])

if ONLY in (None, "parallel"): run_parallel()
if ONLY in (None, "beatapi"): run_beatapi()
(OUT / "manifest.json").write_text(json.dumps(manifest, indent=1))
print(f"window {SINCE} to {D}; manifest at research/{D.isoformat()}/manifest.json")
