# Editing the OpenSynth site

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
title: Historical demand data
icon: book
weight: 50
---

Cleaned public smart meter datasets from the UK, the Netherlands, Germany, and Australia

- Gathered by TU Delft into one consistent format, with an identifier, timestamp, consumption, and resolution for every reading
- Sources include Low Carbon London, Liander open data, and Open Power System Data

[TU Delft electricity consumption dataset](https://huggingface.co/datasets/OpenSynth/TUDelft-Electricity-Consumption-1.0)
```

`weight` sets the order (lower first). `icon` is one of: exchange, analysis, optimize, simulation, diagram, code, chat, mail, calendar, book, shield, users, link, chart. `show: home` or `show: page` limits a card to one place.

## A use case

Each file in `content/use-cases/` is one use case. The first paragraph is the use case itself, shown on the home page and the Use cases page; a case study can be linked at its end in parentheses. Everything after it appears only on the Use cases page: a paragraph of detail, then sources as a list, each `- Type, year: [Title](link)`.

```markdown
---
title: AI training
weight: 40
---

Train and test AI models on realistic demand data before fine-tuning them on an organization's own data

- White paper, 2025: [Synthetic Data for Smart Energy](https://cdn.sanity.io/files/lrxd4jqj/production/5e309155a488a8ef5d4e20660e1699440f197744.pdf)
```

To add a use case or capability, copy an existing file, give it a new name, and change the text and `weight`.

## Rules

- **Text fields to keep in sync.** The tagline and the descriptions at the top of the home page match OpenSynth's project overview at LF Energy, which also feeds the lfenergy.org project page, slides, and printed flyers. To change them, contact LF Energy so every version changes together.
- **Logos.** The OpenSynth logo files are the official ones from [artwork.lfenergy.org](https://artwork.lfenergy.org/); don't edit them. If a logo doesn't show well on a background, change the background instead.
- **Who's involved.** List only organizations that have agreed to be named publicly, and each one only with its logo.
- **Claims.** Link a public source (case study, talk, documentation) for each use case and figure.
- **Style.** Bullets without periods; plain words over jargon.

## Checking your change

The pull request check runs `python3 scripts/check_site.py opensynth` from the repository root: color contrast, logo files, and a clean build. You can run it yourself before opening the pull request.
