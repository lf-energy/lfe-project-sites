# Editing the Power Grid Model site

The site is built with [Hugo](https://gohugo.io/) from the files in this folder. Most changes are an edit to one Markdown file. Open a pull request; an automatic check builds the site and reports any problem before review.

To preview locally, install Hugo (extended, v0.146 or later) and run `hugo server` in this folder, then open http://localhost:1313.

## Where things are

| To change | Edit |
|---|---|
| A capability (home page and Capabilities page) | `content/capabilities/<name>.md`, one file each |
| A use case (home page and Use cases page) | `content/use-cases/<name>.md`, one file each |
| Get started, Community | `content/get-started.md`, `content/community.md` (Markdown) |
| Talks, case studies, articles (Resources page and home page) | `data/resources.yaml` |
| Organizations and logos in "Who's involved" | `data/organizations.yaml`, logo files in `static/images/orgs/` |
| Other sections of a page (introductions, the featured deployment, call to action) | the `blocks:` list at the top of `content/_index.md`, `content/capabilities/_index.md`, or `content/use-cases/_index.md` |
| Menu, footer links, colors | `hugo.toml` |

## A capability

Each file in `content/capabilities/` is one card. The first paragraph is the short description shown on the home page and the Capabilities page. Bullets and a final link below it appear only on the Capabilities page.

```markdown
---
title: Analysis
icon: analysis
weight: 10
---

Power flow, state estimation, and short circuit calculation based on IEC 60909, each for balanced or fully asymmetric (per-phase) grids

- Power flow with a choice of methods: Newton-Raphson for any grid, iterative current for fast time series on radial grids, and linear methods for very large numbers of approximate calculations
- State estimation finds the most probable state of the grid from voltage, power, and current measurements with their uncertainties, and reports how far each measurement is from the estimate
- Short circuit calculation gives minimum or maximum fault currents under IEC 60909, for three-phase and unbalanced faults, to size conductors and breakers and coordinate protection

[Calculations in the docs](https://power-grid-model.readthedocs.io/en/stable/user_manual/calculations.html)
```

`weight` sets the order (lower first). `icon` is one of: exchange, analysis, optimize, simulation, diagram, code, chat, mail, calendar, book, shield, users, link, chart. `show: home` or `show: page` limits a card to one place.

## A use case

Each file in `content/use-cases/` is one use case. The first paragraph is the use case itself, shown on the home page and the Use cases page; a case study can be linked at its end in parentheses. Everything after it appears only on the Use cases page: a paragraph of detail, then sources as a list, each `- Type, year: [Title](link)`.

```markdown
---
title: Daily operations
weight: 10
---

Monitor MV grids in near real time with state estimation from limited measurements, and forecast congestion a day or two ahead to decide how much flexibility to activate and where

- LF Energy Summit talk, 2024: [Distribution system analysis using Power Grid Model](https://lfenergysummit2024.sched.com/event/1ehHh/distribution-system-analysis-using-power-grid-model-peter-salemink-alliander)
```

To add a use case or capability, copy an existing file, give it a new name, and change the text and `weight`.

## Rules

- **Text fields to keep in sync.** The tagline and the descriptions at the top of the home page match Power Grid Model's project overview at LF Energy, which also feeds the lfenergy.org project page, slides, and printed flyers. To change them, contact LF Energy so every version changes together.
- **Logos.** The Power Grid Model logo files are the official ones from [artwork.lfenergy.org](https://artwork.lfenergy.org/); don't edit them. If a logo doesn't show well on a background, change the background instead.
- **Who's involved.** List only organizations that have agreed to be named publicly, and each one only with its logo.
- **Claims.** Link a public source (case study, talk, documentation) for each use case and figure.
- **Style.** Bullets without periods; plain words over jargon.

## Checking your change

The pull request check runs `python3 scripts/check_site.py power-grid-model` from the repository root: color contrast, logo files, and a clean build. You can run it yourself before opening the pull request.
