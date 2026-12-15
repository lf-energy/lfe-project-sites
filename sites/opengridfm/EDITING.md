# Editing the OpenGridFM site

The site is built with [Hugo](https://gohugo.io/) from the files in this folder. Most changes are an edit to one Markdown file. Open a pull request; an automatic check builds the site and reports any problem before review.

To preview locally, install Hugo (extended, v0.146 or later) and run `hugo server` in this folder, then open http://localhost:1313.

## Where things are

Each page is one Markdown file, written top to bottom in the order it appears on the site.

| Page | File |
|---|---|
| Home | `content/_index.md` |
| Capabilities | `content/capabilities/_index.md` |
| Use cases | `content/use-cases/_index.md` |
| Vision | `content/vision.md` |
| Get started, Community | `content/get-started.md`, `content/community.md` |
| Talks, papers, articles (Resources page and home page) | `data/resources.yaml` |
| Organizations and logos in "Who's involved" | `data/organizations.yaml`, logo files in `static/images/orgs/` |
| Menu, footer links, colors, tagline | `hugo.toml` |

## How a page is written

Each `##` heading is one section of the page. The part in braces after it says what kind of section it is:

```markdown
## Beyond power flow {block="cta"}

The longer-term goal is a family of grid foundation models that utilities adapt to their own networks, for problems from forecasting to planning.

[Read the vision](/vision/)
```

- To move a section, move its text. To remove one, delete it. To add one, copy a similar section.
- A line that is only links becomes buttons (or a "more" link under a list of cards).
- `###` headings inside a section are its items: cards on the Capabilities page, steps in "How it works", tabs in "Try it", use cases on the Use cases page. The braces after a `###` heading set its icon, small label, or link, e.g. `### Benchmarking {icon="chart"}`.
- Icons: exchange, analysis, optimize, simulation, diagram, code, chat, mail, calendar, book, shield, users, link, chart.
- A `##` heading with no braces is ordinary text. `{block="aside"}` makes a sidebar panel beside that text: links as `- [Label](link) Short description {icon="book"}`, or facts as `- **License**: Apache 2.0`.
- `<!-- ... -->` is a note for editors; it doesn't show on the site.

A use case is its first paragraph, then a line of detail, then sources as a list, each `- Type, year: [Title](link)`. If you rename a use case, update its link in "What it's used for" on the home page.

## Rules

- **Text fields to keep in sync.** The tagline and description in `hugo.toml` (the home page banner) and the text under "What is OpenGridFM?" on the home page match OpenGridFM's project overview at LF Energy, which also feeds the lfenergy.org project page, slides, and printed flyers. To change them, contact LF Energy so every version changes together.
- **Logos.** The OpenGridFM logo files are the official ones from [artwork.lfenergy.org](https://artwork.lfenergy.org/); don't edit them. If a logo doesn't show well on a background, change the background instead.
- **Who's involved.** List only organizations that have agreed to be named publicly, and each one only with its logo.
- **Claims.** Link a public source (case study, talk, documentation) for each use case and figure.
- **The vision page.** Keep it broad: direction, not dates, versions, or feature lists. Specific plans belong in the project's own roadmap and repositories.
- **Style.** Bullets without periods; plain words over jargon.

## Checking your change

The pull request check runs `python3 scripts/check_site.py opengridfm` from the repository root: color contrast, logo files, and a clean build. You can run it yourself before opening the pull request.
