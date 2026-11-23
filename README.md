# TynePlaces

Twice-weekly local gazette for North Shields, Tynemouth, Cullercoats and Whitley Bay, out Wednesday and Saturday mornings.

Live site (GitHub Pages): https://anorthernman-developer.github.io/tyneplaces-site/

- `editions/DATE/`: each edition. `stories.json` holds the copy and sources, `scores.json` the source reliability scores.
- `about/`: approach, cadence, sources, pipeline, scoring rubric, fanzine, ideas, edition log.
- `fanzine/`: The Fold, the weekly one-sheet A4 zine (HTML and PDF).
- `scripts/`: `research.py` (Parallel and BeatAPI sweep), `score_sources.py` (rubric plus BeatAPI JEV 1.14), `build_edition.py`, `build_fanzine.py`, `build_about.py`, `gen_story_images.py`.

API keys are read from environment variables and are never committed.
