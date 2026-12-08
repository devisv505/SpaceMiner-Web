#!/usr/bin/env python3
"""Makes the site's pictures and videos from the game's own material.

    python tools/make_media.py <path to the game's repository> [--ffmpeg <ffmpeg.exe>]

It reads the store's assets (docs/steamworks) and the trailer's takes (trailer/, which the game's repository ignores)
and writes web-sized copies into assets/img and assets/video. Run it again after the store's pictures change; the
page itself needs no build step.
"""
import argparse
import pathlib
import shutil
import subprocess

SITE = pathlib.Path(__file__).resolve().parent.parent
IMG = SITE / "assets" / "img"
VIDEO = SITE / "assets" / "video"
FONTS = SITE / "assets" / "fonts"

# The store's screenshots, in the page's order: file in docs/steamworks/screenshots/new-models, name on the site.
SHOTS = [
    ("01-laser-mining.png", "laser-mining"),
    ("02-hauling-ore-to-the-lift.png", "hauling-ore"),
    ("05-ship-workshop.png", "ship-workshop"),
    ("04-night-shift.png", "night-shift"),
    ("06-miner-rig-at-dusk.png", "miner-rig"),
    ("03-building-the-outpost.png", "outpost"),
]
# The store's "About this game" loops: file in docs/steamworks/about-this-game, name on the site.
LOOPS = [
    ("01-mine-the-ring.mp4", "mine"),
    ("02-outfit-your-ship_english.mp4", "outfit"),
    ("03-stake-your-claim.mp4", "claim"),
    ("night-shift.mp4", "night"),
    ("04-put-the-rigs-to-work.mp4", "rigs"),
]


def run(ffmpeg, *args):
    subprocess.run([ffmpeg, "-hide_banner", "-loglevel", "error", "-y", *map(str, args)], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("game", type=pathlib.Path, help="the game's repository")
    parser.add_argument("--ffmpeg", default="ffmpeg", help="ffmpeg's executable")
    args = parser.parse_args()
    ff = args.ffmpeg
    store = args.game / "docs" / "steamworks"
    trailer = args.game / "trailer"
    for folder in (IMG, VIDEO, FONTS):
        folder.mkdir(parents=True, exist_ok=True)

    # The logo, the sharing card and the icons.
    run(ff, "-i", store / "library-assets" / "library-logo.png", "-vf", "scale=960:-1:flags=lanczos", IMG / "logo.png")
    run(ff, "-i", store / "capsules" / "main-capsule.png", "-vf",
        "scale=1200:630:force_original_aspect_ratio=increase:flags=lanczos,crop=1200:630", "-q:v", "3", IMG / "og.jpg")
    run(ff, "-i", store / "icons" / "app-icon.jpg", "-vf", "scale=180:180:flags=lanczos", IMG / "icon-180.png")
    run(ff, "-i", store / "icons" / "app-icon.jpg", "-vf", "scale=32:32:flags=lanczos", IMG / "icon-32.png")
    shutil.copyfile(store / "icons" / "shortcut-icon.ico", SITE / "favicon.ico")

    # The screenshots: full size for the viewer, a small one for the grid.
    for source, name in SHOTS:
        shot = store / "screenshots" / "new-models" / source
        run(ff, "-i", shot, "-q:v", "3", IMG / f"shot-{name}.jpg")
        run(ff, "-i", shot, "-vf", "scale=800:450:flags=lanczos", "-q:v", "4", IMG / f"shot-{name}-small.jpg")

    # The feature loops and a still of each for before they load.
    for source, name in LOOPS:
        loop = store / "about-this-game" / source
        run(ff, "-i", loop, "-an", "-c:v", "libx264", "-crf", "24", "-preset", "slow", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", VIDEO / f"loop-{name}.mp4")
        run(ff, "-i", loop, "-frames:v", "1", "-q:v", "4", IMG / f"loop-{name}.jpg")

    # The hero: the station at night, ten seconds, silent, with its first frame as the poster.
    hero = trailer / "footage" / "raw" / "s13_dusk.mp4"
    run(ff, "-ss", "8", "-t", "10", "-i", hero, "-an", "-vf", "scale=1280:720:flags=lanczos,fps=30", "-c:v", "libx264",
        "-crf", "27", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", VIDEO / "hero.mp4")
    run(ff, "-ss", "8", "-i", hero, "-frames:v", "1", "-vf", "scale=1600:900:flags=lanczos", "-q:v", "4",
        IMG / "hero.jpg")

    # The store's trailer at 720p.
    run(ff, "-i", trailer / "SpaceMiner - Iron in Orbit - Steam End Card.mp4", "-vf", "scale=1280:720:flags=lanczos",
        "-c:v", "libx264", "-crf", "25", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
        "-movflags", "+faststart", VIDEO / "trailer.mp4")
    run(ff, "-ss", "6", "-i", VIDEO / "trailer.mp4", "-frames:v", "1", "-q:v", "4", IMG / "trailer.jpg")

    # The game's two typefaces (SIL Open Font License).
    for font in ("Oxanium-Variable.ttf", "AzeretMono-Variable.ttf"):
        shutil.copyfile(trailer / "short_demo" / "assets" / "fonts" / font, FONTS / font)

    total = sum(f.stat().st_size for f in (SITE / "assets").rglob("*") if f.is_file())
    print(f"assets: {total / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
