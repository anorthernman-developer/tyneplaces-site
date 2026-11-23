# Next 7 days: how to update

The "Next 7 days" list is data-driven. Edit the data, run one script, and both pages update.

| File | Role |
| --- | --- |
| `next-7-days.json` | The source of truth. Hand-edit this file or have the routine rewrite it. |
| `build_next_7_days.py` | Builds the section from the JSON. Uses the Python standard library only. |
| `next-7-days.html` | The full-week page. **Generated, so don't hand-edit it.** |
| `index.html` | The home page. Its short list sits between `<!-- next-7-days:start -->` and `<!-- next-7-days:end -->`, and its CSS between `/* next-7-days:css:start */` and `/* next-7-days:css:end */`. **Both blocks are generated. Edit everything outside the markers as normal.** |

## Edition refresh (Wednesday and Saturday mornings, Europe/London)

1. Open today's edition at `/workspace/briefs/daily-YYYY-MM-DD/edition.md` (the folder keeps its old name). Note every dated event, meeting or deadline that falls between today and today + 6 days, counting both ends.
2. Rewrite `next-7-days.json`. In `items`, add new entries, fix any changed details, and remove anything that was cancelled. Put deadlines more than 7 days away in `coming_soon`.
3. Run:
   ```
   cd /workspace/tyneplaces && python3 build_next_7_days.py --today "$(TZ=Europe/London date +%F)"
   ```
   `--today` rolls the window to today through today + 6 and updates `generated`. It also:
   - drops items that ended before today
   - moves `coming_soon` entries into `items` once they fall inside the window
   - sorts by date
   - writes the JSON back
   - rebuilds `next-7-days.html` and the home-page block

   If you run it without `--today`, it rebuilds using the window already stored in the JSON.
4. Check the output line, for example `Window Monday 5 to Sunday 11 October 2026: 3 item(s) ...`. If the data is invalid, the script exits with code 1 and writes nothing.

## Item schema

Each entry in `items` and in `coming_soon` uses this schema:

```json
{
  "date": "2026-10-05",          // required, ISO start date (Europe/London)
  "end_date": "2026-10-11",      // optional, last day of a run or exhibition
  "title": "North Tyneside Restaurant Week",
  "place": "Whitley Bay, North Shields, Tynemouth, Cullercoats",
  "category": "Events",          // Events | Council | Planning | Business | Transport | ...
  "summary": "One plain line. Put times and venues here.",
  "url": "https://…",            // the source we checked (http/https)
  "source": "Publisher name"
}
```

## Editorial rules

- **Beat.** Cover North Shields, Tynemouth, Whitley Bay and Cullercoats. Include North Tyneside-wide items only when they matter to the coast, such as Cabinet decisions, the Local Plan or borough schemes.
- **Sources.** Every item comes from the verified daily edition or a primary source that you open and check. Don't take items from aggregator listings or raw search results on their own, and don't invent events, times or venues.
- **Dates.** Runs that start inside the window but end after it, such as an exhibition, keep their real `end_date`.
- **Style.** British English, plain and dated. No hype, and no metrics the source doesn't give.
- **Empty week.** If nothing qualifies, leave `items` empty. The pages then show "Nothing dated on the coast this week that we have checked."
- **Home page.** It shows up to 5 items (`HOME_LIMIT`) and 3 coming-soon links (`SOON_LIMIT`). Change these at the top of the script.
- **Styling.** All section CSS lives in `WEEK_CSS` in the script and uses tokens from `tokens.css` only. Don't use raw colours or new font families. IBM Plex Mono stays limited to the masthead dateline and the colophon.
