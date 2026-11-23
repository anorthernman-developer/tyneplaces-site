#!/usr/bin/env python3
"""Generate cinematic editorial story images for TynePlaces via Gemini."""
from __future__ import annotations

import os
import sys
import time
from pathlib import Path

from google import genai
from google.genai import types

OUT = Path(__file__).resolve().parents[1] / "images" / "stories"
MODEL = "gemini-2.5-flash-image"

BASE = (
    "Photorealistic editorial newspaper photograph, North East England coastal atmosphere, "
    "cool grey daylight, cinematic but restrained, no text, no logos, no watermarks, "
    "no identifiable real politicians' faces, no celebrity likenesses. "
)

STORIES = [
    {
        "slug": "nurdle-spill-blue-flag-longsands",
        "prompt": BASE
        + "Wide shot of Tynemouth Longsands beach at low tide, pale sand and North Sea, "
        "tiny white plastic nurdle pellets scattered along the tide line in the foreground, "
        "Blue Flag style coastal atmosphere without any flag or logo visible, sombre documentary feel.",
    },
    {
        "slug": "8-south-parade-hmo",
        "prompt": BASE
        + "Victorian terrace frontages on a seaside parade street in Whitley Bay, North East England, "
        "guest-house bay windows, muted paint, overcast coastal light, planning-story atmosphere, "
        "no people in focus, no readable house numbers or signs.",
    },
    {
        "slug": "phoenix-tap-new-manager",
        "prompt": BASE
        + "Warm interior of a traditional British pub in Whitley Bay, polished bar, pint glasses, "
        "soft evening lamps, empty stools suggesting a fresh start, no faces, no brand logos.",
    },
    {
        "slug": "playhouse-whitley-bay-shows",
        "prompt": BASE
        + "Exterior of a classic British seaside theatre at dusk, Whitley Bay playhouse atmosphere, "
        "marquee lights glowing softly, empty pavement, no readable titles or logos.",
    },
    {
        "slug": "north-shields-metro-lift",
        "prompt": BASE
        + "Underground metro station platform in North Shields style, tiled walls, yellow safety line, "
        "closed lift doorway or out-of-service atmosphere without readable signage text, "
        "empty platform, cool fluorescent light.",
    },
    {
        "slug": "tom-bailey-joins-greens",
        "prompt": BASE
        + "Symbolic civic image: empty council chamber benches and green voting papers on a desk, "
        "or Tynemouth coastal green civic atmosphere with council architecture, "
        "NO human faces, NO politician likeness, NO campaign branding.",
    },
    {
        "slug": "vicarage-street-fire-case",
        "prompt": BASE
        + "Sombre civic atmosphere: Newcastle Crown Court style stone courthouse exterior in soft rain, "
        "or quiet North Shields residential street at dawn with no fire, no smoke, no victims, "
        "no graphic content, respectful documentary tone, empty street.",
    },
    {
        "slug": "front-lead-hero",
        "prompt": BASE
        + "Aerial-feeling wide coastal panorama of the north Tyne mouth: Tynemouth headland, "
        "Longsands curve, grey North Sea, modern digital-newspaper lead image, empty of people.",
    },
]


def save_image(slug: str, data: bytes, mime: str) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    ext = ".png" if "png" in (mime or "") else ".jpg" if "jpeg" in (mime or "") else ".png"
    path = OUT / f"{slug}{ext}"
    path.write_bytes(data)
    # Optional WebP via Pillow
    try:
        from PIL import Image
        import io

        im = Image.open(io.BytesIO(data))
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGB")
        webp = OUT / f"{slug}.webp"
        im.save(webp, "WEBP", quality=82, method=4)
        # Prefer webp if smaller; keep png too for fallback
        print(f"  wrote {path.name} ({path.stat().st_size // 1024}KB) + {webp.name} ({webp.stat().st_size // 1024}KB)")
    except Exception as e:
        print(f"  wrote {path.name} ({path.stat().st_size // 1024}KB); webp skip: {e}")
    return path


def generate_one(client: genai.Client, slug: str, prompt: str, attempt: int = 1) -> bool:
    out_png = OUT / f"{slug}.png"
    out_webp = OUT / f"{slug}.webp"
    if out_webp.exists() or out_png.exists():
        print(f"SKIP {slug} (exists)")
        return True
    print(f"GEN  {slug} (attempt {attempt})…")
    try:
        resp = client.models.generate_content(
            model=MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(response_modalities=["IMAGE", "TEXT"]),
        )
        for part in resp.candidates[0].content.parts:
            inline = getattr(part, "inline_data", None)
            if inline and inline.data:
                save_image(slug, inline.data, getattr(inline, "mime_type", "image/png") or "image/png")
                return True
        print(f"  no image part for {slug}")
        return False
    except Exception as e:
        print(f"  ERROR {slug}: {e}")
        return False


def main() -> int:
    global STORIES
    if len(sys.argv) > 1:
        import json
        STORIES_FILE = Path(sys.argv[1])
        STORIES = [{"slug": x["slug"], "prompt": BASE + x["prompt"]} for x in json.loads(STORIES_FILE.read_text())]
    key = os.environ.get("GOOGLE_API_KEY")
    if not key:
        print("GOOGLE_API_KEY not set", file=sys.stderr)
        return 1
    client = genai.Client(api_key=key)
    # Reuse probe as nurdles if present and target missing
    probe = OUT / "_probe-nurdles.png"
    target = OUT / "nurdle-spill-blue-flag-longsands.png"
    if probe.exists() and not target.exists() and not (OUT / "nurdle-spill-blue-flag-longsands.webp").exists():
        data = probe.read_bytes()
        save_image("nurdle-spill-blue-flag-longsands", data, "image/png")
        print("Reused _probe-nurdles.png → nurdle-spill-blue-flag-longsands")

    failed = []
    for story in STORIES:
        ok = generate_one(client, story["slug"], story["prompt"], 1)
        if not ok:
            time.sleep(2)
            simpler = (
                "Photorealistic editorial photo, North East England coast, cool daylight, "
                "no text no logos no faces. " + story["slug"].replace("-", " ")
            )
            ok = generate_one(client, story["slug"], simpler, 2)
        if not ok:
            failed.append(story["slug"])
        time.sleep(1)
    if failed:
        print("FAILED:", ", ".join(failed))
        return 2
    print("All images OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
