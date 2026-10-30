# Editing the GEISA site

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
title: Application and device management
icon: users
weight: 10
---

One management system for devices and applications from different vendors, based on OMA LwM2M over CoAP, covering registration, firmware updates, and application install, activation, and removal

- A utility can manage devices from different meter platform vendors from a single head-end, and deploy applications from different vendors to them
- Platform vendors don't have to supply a head-end system for their devices to run edge applications

[Specification](https://spec.geisa-energy.org/)
```

`weight` sets the order (lower first). `icon` is one of: exchange, analysis, optimize, simulation, diagram, code, chat, mail, calendar, book, shield, users, link, chart. `show: home` or `show: page` limits a card to one place.

## A use case

Each file in `content/use-cases/` is one use case. The first paragraph is the use case itself, shown on the home page and the Use cases page; a case study can be linked at its end in parentheses. Everything after it appears only on the Use cases page: a paragraph of detail, then sources as a list, each `- Type, year: [Title](link)`.

```markdown
---
title: DER communications
weight: 50
---

Connect customer DER that speak SunSpec Modbus to the utility's IEEE 2030.5 DERMS through a translation application on the meter

The translation application passes messages in both directions, so the utility can reach a customer device that only speaks SunSpec Modbus.

- Use case: [DER Communications](https://lf-energy.atlassian.net/wiki/spaces/GEISA/pages/1045004289)
```

To add a use case or capability, copy an existing file, give it a new name, and change the text and `weight`.

## Rules

- **Text fields to keep in sync.** The tagline and the descriptions at the top of the home page match GEISA's project overview at LF Energy, which also feeds the lfenergy.org project page, slides, and printed flyers. To change them, contact LF Energy so every version changes together.
- **Logos.** The GEISA logo files are the official ones from [artwork.lfenergy.org](https://artwork.lfenergy.org/); don't edit them. If a logo doesn't show well on a background, change the background instead.
- **Who's involved.** List only organizations that have agreed to be named publicly, and each one only with its logo.
- **Claims.** Link a public source (case study, talk, documentation) for each use case and figure.
- **Style.** Bullets without periods; plain words over jargon.

## Checking your change

The pull request check runs `python3 scripts/check_site.py geisa` from the repository root: color contrast, logo files, and a clean build. You can run it yourself before opening the pull request.
