# Editing the SEAPATH site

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
title: Cybersecurity
icon: shield
weight: 50
---

Hardening tested against ANSSI BP-028; independent security audit and threat model (2024)

- Status of each ANSSI-BP-028 recommendation published in the wiki
- Disk encryption, secrets protection, process isolation, privilege management, and encrypted connections
- [Audit and threat model](https://lfenergy.org/lf-energy-seapath-project-completes-security-audit-and-threat-model/) by Ada Logics, coordinated by OSTIF, with an ISA/IEC 62443 assessment

[Cybersecurity on SEAPATH](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/551288856)
```

`weight` sets the order (lower first). `icon` is one of: exchange, analysis, optimize, simulation, diagram, code, chat, mail, calendar, book, shield, users, link, chart. `show: home` or `show: page` limits a card to one place.

## A use case

Each file in `content/use-cases/` is one use case. The first paragraph is the use case itself, shown on the home page and the Use cases page; a case study can be linked at its end in parentheses. Everything after it appears only on the Use cases page: a paragraph of detail, then sources as a list, each `- Type, year: [Title](link)`.

```markdown
---
title: Change functions without new hardware
weight: 20
group: grid-operators
---

Add or update substation functions without installing new hardware

New functions are deployed as virtual machines, or as containers since SEAPATH 2.0, with the same Ansible tooling that configures the rest of the platform.

- LF Energy Summit talk, 2025: [Streamlining SEAPATH Deployment and Management in Electrical Substations](https://lfenergysummiteu2025.sched.com/event/26J6Y/streamlining-seapath-deployment-and-management-in-electrical-substations-matias-vara-red-hat-erwann-roussy-savoir-faire-linux)
```

`group:` puts a use case under one of the page's audience headings (`grid-operators` or `vendors`). The home page shows only `grid-operators`.

To add a use case or capability, copy an existing file, give it a new name, and change the text and `weight`.

## Rules

- **Text fields to keep in sync.** The tagline and the descriptions at the top of the home page match SEAPATH's project overview at LF Energy, which also feeds the lfenergy.org project page, slides, and printed flyers. To change them, contact LF Energy so every version changes together.
- **Logos.** The SEAPATH logo files are the official ones from [artwork.lfenergy.org](https://artwork.lfenergy.org/); don't edit them. If a logo doesn't show well on a background, change the background instead.
- **Who's involved.** List only organizations that have agreed to be named publicly, and each one only with its logo.
- **Claims.** Link a public source (case study, talk, documentation) for each use case and figure.
- **Style.** Bullets without periods; plain words over jargon.

## Checking your change

The pull request check runs `python3 scripts/check_site.py seapath` from the repository root: color contrast, logo files, and a clean build. You can run it yourself before opening the pull request.
