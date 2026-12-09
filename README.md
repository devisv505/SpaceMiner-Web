# Space Miner: Orbital Claim, the website

One static page for the game, served by GitHub Pages at https://spaceminergame.com/. There is no build step: what is
in this folder is what gets served.

```
index.html            the page
CNAME                 the site's domain, for GitHub Pages (written by its settings page)
robots.txt            lets every crawler in and names the sitemap
sitemap.xml           the page, its screenshots and its trailer, for search engines
404.html              shown for an address that does not exist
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

## Publishing

Every push to `main` of `devisv505/SpaceMiner-Web` updates the site a minute later (Settings → Pages: "Deploy from a
branch", `main`, `/ (root)`, custom domain `spaceminergame.com`).

The domain's DNS (at Hostinger) must hold only GitHub's records for the site: four A records for `@`
(`185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`) and a CNAME for `www` to
`devisv505.github.io`. Any other A or AAAA record for `@`, such as the registrar's parking address, sends some visitors
to the wrong server and keeps GitHub from issuing the HTTPS certificate.

All paths in the page are relative, so it also works under another address; `404.html` alone starts its paths at
the site's root.

## Search engines

- `index.html` carries the title (about 50 to 60 characters), the description (under 160), the canonical address,
  the sharing card and a `application/ld+json` block that describes the site, the studio and the game. When the
  page's text or the game's state changes (Early Access starts, a price, new platforms), change that block with it:
  it must say what the page says.
- `sitemap.xml` lists the page with its screenshots and trailer. Set its `lastmod` to the day the content last
  changed, and keep its picture list in step with the screenshots on the page.
- Google learns of the sitemap from `robots.txt`, but it goes faster by hand, once: in Google Search Console add the
  property `spaceminergame.com` (type "Domain", verified by a TXT record in the domain's DNS), then Sitemaps → enter
  `sitemap.xml` → Submit, and URL inspection → `https://spaceminergame.com/` → Request indexing. Bing Webmaster Tools
  can import the property from Search Console.
- The site's address lives in `index.html` (canonical, `og:`, `twitter:`, the JSON block), `robots.txt` and
  `sitemap.xml`. All of them change if the site moves.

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
