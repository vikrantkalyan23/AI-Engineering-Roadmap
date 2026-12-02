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
```

This is a static HTML/CSS project with existing browser scripts; no build step or package installation is required. External learning resources remain linked. Google Fonts requires an internet connection; system fonts provide a fallback.

## Visual theme

The shared navy and teal theme lives in `assets/css/theme.css`; the roadmap chooser uses `assets/css/landing.css`. `assets/js/theme.js` adds scroll reveals, reading progress, and back-to-top navigation. Animations respect reduced-motion preferences. All pages work without a build step.

## Deploy under /roadmap/

Build the upload package from the current source:

```sh
python3 scripts/package_site.py
```

This creates `dist/roadmap/` and `roadmap-deploy.zip`. Upload the generated `roadmap/` folder into your website's document root, or extract the ZIP there. The resulting entry point is `/roadmap/index.html`. Do not extract it inside an existing `roadmap/` folder, which would create `/roadmap/roadmap/`.

The package includes every local stylesheet and script with a content-based filename. HTML references are rewritten to those names so updated releases cannot reuse older cached assets. Rebuild and upload the entire package after changes, including its `assets/` directory. The landing page uses `assets/css/landing.css` in source to distinguish it from the roadmap overview stylesheets.

## Shared assets and cleanup

Repeated roadmap layouts live in the shared `level-navigation.css`, `level-layout.css`, `supplement-layout.css`, and `accelerated-layout.css` stylesheets. Common roadmap behavior lives in `assets/js/roadmap.js`. Their original load order is preserved.

The packager follows local HTML and CSS references and includes only reachable files. Finder metadata, source scripts, documentation, and unused assets are excluded from the deployment ZIP. Rebuilding replaces the previous `dist/roadmap/` output, removing obsolete versioned assets.
