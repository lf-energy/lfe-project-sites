# Editing the Power Grid Model site

The site is built with [Hugo](https://gohugo.io/) from the files in this folder. Most changes are an edit to one Markdown file. Open a pull request; an automatic check builds the site and reports any problem before review.

To preview locally, install Hugo (extended, v0.146 or later) and run `hugo server` in this folder, then open http://localhost:1313.

## Where things are

Each page is one Markdown file, written top to bottom in the order it appears on the site.

| Page | File |
|---|---|
| Home | `content/_index.md` |
| Capabilities | `content/capabilities/_index.md` |
| Use cases | `content/use-cases/_index.md` |
| Get started, Community, Resources | `content/get-started.md`, `content/community.md`, `content/resources.md` |
| Talks, case studies, articles (Resources page and home page) | `data/resources.yaml` |
| Organizations and logos in "Who's involved" | `data/organizations.yaml`, logo files in `static/images/orgs/` |
| Menu, footer links, colors, tagline | `hugo.toml` |

## How a page is written

Each `##` heading is one section of the page. The part in braces after it says what kind of section it is:

```markdown
## Join the community {block="cta"}

Follow the mailing list, chat on Slack, or join a community meeting.

[Get involved](/community/) [Slack](https://lfenergy.slack.com/)
```

- To move a section, move its text. To remove one, delete it. To add one, copy a similar section.
- A line that is only links becomes buttons, or the "more" link of a section with cards.
- `###` headings inside a section are its items: cards, use cases, options to compare, code samples. The braces after a `###` heading set its icon, label, or link, e.g. `### Analysis {icon="chart"}`.
- A card or use case is its first paragraph, then any bullets, detail, and sources, each source as `- Type, year: [Title](link)`.
- Icons: exchange, analysis, optimize, simulation, diagram, code, chat, mail, calendar, book, shield, users, link, chart.
- A `##` heading with no braces is ordinary text. `{block="aside"}` makes a sidebar panel beside that text: links as `- [Label](link) Short description {icon="book"}`, or facts as `- **License**: Apache 2.0`.
- `<!-- ... -->` is a note for editors; it doesn't show on the site.

The home page lists capabilities and use cases by title, linking to their pages. If you rename or add one, update that list too.

## Rules

- **Text fields to keep in sync.** The tagline and description in `hugo.toml` (the home page banner) and the text under "What is Power Grid Model?" on the home page match Power Grid Model's project overview at LF Energy, which also feeds the lfenergy.org project page, slides, and printed flyers. To change them, contact LF Energy so every version changes together.
- **Logos.** The Power Grid Model logo files are the official ones from [artwork.lfenergy.org](https://artwork.lfenergy.org/); don't edit them. If a logo doesn't show well on a background, change the background instead.
- **Who's involved.** List only organizations that have agreed to be named publicly, and each one only with its logo.
- **Claims.** Link a public source (case study, talk, documentation) for each use case and figure.
- **Style.** Bullets without periods; plain words over jargon.

## Checking your change

The pull request check runs `python3 scripts/check_site.py power-grid-model` from the repository root: color contrast, logo files, and a clean build. You can run it yourself before opening the pull request.
