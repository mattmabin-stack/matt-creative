# Matt Creative: portfolio website

Source for Matt Mabin's portfolio site, exported from the Claude Design canvas "Matt Mabin — Portfolio Website".

## What's here

- `project/Main.dc.html`: the home page (intro splash, header, work grid, about, contact)
- `project/Case.dc.html`: Roche case study
- `project/Tmg.dc.html`: TMG case study
- `project/Malmstone.dc.html`: The Malmstone Edit (home-planning app) case study
- `project/Wizzard.dc.html`: Access Infinity "State of Market Access in 2024" report case study
- `project/Lodresso.dc.html`: Ergonomic Solutions × Lodresso ISE 2026 kiosk screens case study
- `project/Other*.dc.html`: one page per Other work category (Motion, Websites, PowerPoints, Interactive PDFs, Socials, Emails, Posters, Logo & artwork, Book covers)
- `project/canvas.json`: canvas layout (artboard positions and notes)
- `assets/`: every image and PDF the pages use

## Asset paths

In the pages, images are referenced as `/_blob/<id>`. Each one is saved here as `assets/<id>.<ext>`. To view the pages outside the canvas, rewrite `/_blob/<id>` to `../assets/<id>.<ext>`.

Brand: Urbanist; navy #1d2735, accent #f0405a, link red #d42a47, pink #ff7a8c, light background #f6f5f3.

## The website

`docs/` is the live site, built for GitHub Pages: `index.html` is the home page and each case study has its own page. Rebuild it after changing anything in `project/` with:

```
python3 tools/build.py
```

`tools/dc-lite.js` is a small runtime that lets the pages run outside the canvas (the work filter, the other-work galleries and the TMG before/after slider).

## The 2027 home page

`home-2027/` is the new home page: plain HTML, no build step needed to edit it. `index.html` is the page, `content.js` holds the case studies and Other work, `img/` holds the pictures, videos and head-lift frames, and the CV is the PDF beside them. `tools/build.py` copies it to `docs/2027/`, so it sits at `/2027/` on the site and leaves the current home page as it is.
