# Space Miner: Orbital Claim, the website

One static page for the game, made for GitHub Pages. There is no build step: what is in this folder is what gets
served.

```
index.html            the page
assets/css/site.css   its look (the game's HUD colours and typefaces)
assets/js/site.js     looping clips, the screenshot and trailer viewer, entrances
assets/img            logo, screenshots, posters, icons, the sharing card
assets/video          the feature loops, the hero clip, the trailer
assets/fonts          Oxanium and Azeret Mono
tools/make_media.py   remakes assets/img and assets/video from the game's repository
.nojekyll             tells GitHub Pages to serve the files as they are
```

## Look at it locally

```
python -m http.server 8765 --bind 127.0.0.1
```

Then open http://127.0.0.1:8765/. Opening `index.html` straight from the disk also works, but Steam's widget may
stay empty there.

## Publish on GitHub Pages

1. Create a repository on GitHub and push this folder to its `main` branch.
2. In the repository: Settings → Pages → Source "Deploy from a branch", branch `main`, folder `/ (root)`, Save.
3. A minute later the site is at `https://<account>.github.io/<repository>/`. Every push to `main` updates it.

All paths in the page are relative, so it works at that address, at `https://<account>.github.io/` (a repository
named `<account>.github.io`) and on a domain of your own (Settings → Pages → Custom domain) without changes.

Sharing cards (Discord, X, Facebook) need full addresses: the `og:url` and `og:image` lines in `index.html` name
`https://devisv505.github.io/SpaceMiner-Web/`. Change both if the site moves.

## What to keep up to date

- The chip over the logo ("Free demo out now · Windows · Mac") and the "Demo now. Early Access next." section say
  where the game stands; change them when Early Access starts.
- The Steam links use the game's app 5603970; "Install the demo directly" uses the demo's app 5605420.
- The Discord invite is the game's own public one.

## Remaking the pictures and videos

When the store's screenshots or loops change:

```
python tools/make_media.py <path to the game's repository> --ffmpeg <path to ffmpeg>
```

It reads `docs/steamworks` (logo, capsule, icons, screenshots, "About this game" loops) and `trailer/` (the hero take,
the trailer, the fonts) and writes web-sized copies here. The lists at the top of the script say which file goes
where.

## Fonts

Oxanium and Azeret Mono are under the SIL Open Font License 1.1, which allows shipping them with a site. Each file
carries its copyright and licence in its own metadata.
