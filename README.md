# AI Engineering Roadmaps

Two learning paths covering AI engineering:

- **[Full roadmap](full/index.html)**: 16 levels, from software engineering fundamentals to production systems and interview preparation.
- **[Accelerated roadmap](accelerated/index.html)**: a 100-day path with six modules, projects, and interview preparation.

## Browse locally

Open `index.html` in your browser, or run:

```sh
python3 -m http.server 8000
```

Visit <http://localhost:8000> to choose a roadmap. Each version has its own overview, with links between versions and local navigation throughout.

## Project structure

```text
index.html                 Roadmap chooser
full/
  index.html               Full roadmap overview
  levels/                  Levels 00–15
accelerated/
  index.html               100-day roadmap overview
  modules/                 Modules 01–06
  projects.html            Accelerated projects
  interview-prep.html      Accelerated interview preparation
assets/
  css/                     Shared, deduplicated stylesheets
  js/                      Browser interactions and animations
```

This is a static HTML/CSS project with existing browser scripts; no build step or package installation is required. External learning resources remain linked. Google Fonts requires an internet connection; system fonts provide a fallback.

## Visual theme

The shared navy and teal theme lives in `assets/css/theme.css`; the roadmap chooser uses `assets/css/landing.css`. `assets/js/theme.js` adds scroll reveals, reading progress, and back-to-top navigation. Animations respect reduced-motion preferences. All pages work without a build step.

## Deploy under /roadmap/

Upload these files and folders directly into your website's `/roadmap/` directory:

- `index.html`
- `full/`
- `accelerated/`
- `assets/`

The entry point is `/roadmap/index.html`. Keep this folder structure intact so relative CSS, JavaScript, and page links resolve correctly. Upload the complete `assets/` folder whenever styles or scripts change. If your hosting uses a CDN, purge its cache after updating assets.

## Shared assets and cleanup

Repeated roadmap layouts live in the shared `level-navigation.css`, `level-layout.css`, `supplement-layout.css`, and `accelerated-layout.css` stylesheets. Common roadmap behavior lives in `assets/js/roadmap.js`. Their original load order is preserved.
