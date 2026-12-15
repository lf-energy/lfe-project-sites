# Editing the OpenGridFM site

The site is built with [Hugo](https://gohugo.io/) from the files in this folder. Most changes are an edit to one Markdown file. Open a pull request; an automatic check builds the site and reports any problem before review.

To preview locally, install Hugo (extended, v0.146 or later) and run `hugo server` in this folder, then open http://localhost:1313.

## Where things are

| To change | Edit |
|---|---|
| A section of the home page | `content/home/<section>.md`, one file each (see below) |
| A capability (home page and Capabilities page) | `content/capabilities/<name>.md`, one file each |
| A use case (home page and Use cases page) | `content/use-cases/<name>.md`, one file each |
| Get started, Community | `content/get-started.md`, `content/community.md` (Markdown) |
| Vision | `content/vision.md`: the Markdown at the bottom is the opening essay; the list of problem areas is in its `blocks:` list |
| Talks, case studies, articles (Resources page and home page) | `data/resources.yaml` |
| Organizations and logos in "Who's involved" | `data/organizations.yaml`, logo files in `static/images/orgs/` |
| Other sections of the Capabilities and Use cases pages | the `blocks:` list at the top of `content/capabilities/_index.md` or `content/use-cases/_index.md` |
| Menu, footer links, colors | `hugo.toml` |

## The home page

Each file in `content/home/` is one section of the home page. `weight` sets the order (lower first). To move a section, change its weight; to drop one, delete its file; to add one, copy a file and change it. `block` says what kind of section it is, and `title` is its heading. The text is the Markdown under the front matter.

```markdown
---
title: Beyond power flow
block: cta
weight: 70
buttons:
  - { label: Read the vision, url: /vision/ }
---

The longer-term goal is a family of grid foundation models that utilities adapt to their own networks, for problems from forecasting to planning.
```

In `how-it-works.md` each `###` heading is one step; the part in braces sets its small label, icon, and link. In `try-it.md` each `###` heading is one tab: a code block, then a line of notes. The banner text (`banner.md`) and the text in `what-is-opengridfm.md` come from OpenGridFM's project overview at LF Energy; see Rules.

## A capability

Each file in `content/capabilities/` is one card. The first paragraph is the short description shown on the home page and the Capabilities page. Bullets and a final link below it appear only on the Capabilities page.

```markdown
---
title: Benchmarking
icon: chart
weight: 30
---

Data validation, and comparison of models against AC and DC power flow baselines and solver runtimes

- Checks generated data for integrity and physical consistency before training
- Logs solver runtimes alongside each dataset, so model speed is compared on the same scenarios

[Validation commands in the datakit docs](https://gridfm.github.io/gridfm-datakit/)
```

`weight` sets the order (lower first). `icon` is one of: exchange, analysis, optimize, simulation, diagram, code, chat, mail, calendar, book, shield, users, link, chart. `show: home` or `show: page` limits a card to one place.

## A use case

Each file in `content/use-cases/` is one use case. The first paragraph is the use case itself, shown on the home page and the Use cases page; a case study can be linked at its end in parentheses. Everything after it appears only on the Use cases page: a paragraph of detail, then sources as a list, each `- Type, year: [Title](link)`.

```markdown
---
title: Training datasets
weight: 10
---

Generate realistic power flow and optimal power flow datasets to train and benchmark machine learning models

Public grid data rarely covers enough operating conditions to train a model. gridfm-datakit perturbs a grid's load, topology, and generation to produce many solved scenarios.

- Research paper, 2025: [gridfm-datakit-v1](https://arxiv.org/abs/2512.14658)
```

To add a use case or capability, copy an existing file, give it a new name, and change the text and `weight`.

## Rules

- **Text fields to keep in sync.** The tagline and description in `hugo.toml` (the home page banner) and the text in `content/home/what-is-opengridfm.md` match OpenGridFM's project overview at LF Energy, which also feeds the lfenergy.org project page, slides, and printed flyers. To change them, contact LF Energy so every version changes together.
- **Logos.** The OpenGridFM logo files are the official ones from [artwork.lfenergy.org](https://artwork.lfenergy.org/); don't edit them. If a logo doesn't show well on a background, change the background instead.
- **Who's involved.** List only organizations that have agreed to be named publicly, and each one only with its logo.
- **Claims.** Link a public source (case study, talk, documentation) for each use case and figure.
- **The vision page.** Keep it broad: direction, not dates, versions, or feature lists. Specific plans belong in the project's own roadmap and repositories.
- **Style.** Bullets without periods; plain words over jargon.

## Checking your change

The pull request check runs `python3 scripts/check_site.py opengridfm` from the repository root: color contrast, logo files, and a clean build. You can run it yourself before opening the pull request.
