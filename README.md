# LF Energy project sites

Markdown-based marketing sites for LF Energy projects, built with [Hugo](https://gohugo.io/) (extended, v0.146 or later).
One shared theme, one folder per project.

```
themes/lfe-project/   shared theme: layouts, block partials, CSS
sites/<project>/      one project's site
  EDITING.md          for the project's maintainers: what to edit where
  hugo.toml           name, logo, brand colors, menus, footer links
  content/            one Markdown file per page, written as sections (see "Pages written as Markdown
                      sections"); capabilities/_index.md and use-cases/_index.md are those two pages
  data/*.yaml         organizations and resources, reused across pages
  static/images/      logos (from lf-energy/artwork) and images
  SOURCES.md          where the copy came from
```

## Run a site locally

```bash
cd sites/powsybl
hugo server        # http://localhost:1313
hugo --minify      # builds to sites/powsybl/public/
```

## Review builds (GitHub Pages)

Every push to `main` builds all sites with `scripts/build_all.sh` and publishes them through `.github/workflows/pages.yml`, one folder per project with an index page. `relativeURLs = true` in each `hugo.toml` lets a site run from a subfolder. To preview the combined build locally: `scripts/build_all.sh _site && python3 -m http.server -d _site`.

## Check a site

```bash
python3 scripts/check_site.py seapath
```

Checks colour contrast (WCAG AA), that `data/organizations.yaml` matches the overview's Public: Yes adopters and every logo file exists, whether the overview has changed since `sourceCommit`, and that Hugo builds without warnings. Run it before every review. Without the private project-ecosystem repository (project maintainers, pull request checks) the overview comparisons are skipped. `.github/workflows/check.yml` runs it for every site on each pull request.

## Design rules

Carried over from the flyers where the reasoning holds on the web; print-only constraints (logo caps, column balancing, QR codes) are not.

- Project logos are the official files from lf-energy/artwork (artwork.lfenergy.org), unmodified. If the color icon disappears on the dark home banner, give the hero block `style: light` (OpenSTEF, OpenSynth) rather than recoloring it.
- Same type family as the flyers: DM Serif Display headings, DM Sans text, self-hosted from the theme.
- One accent per project, from the logo, at least 4.5:1 on white (`secondaryText`). If the project has a flyer, use its approved accent. Accents stay few: the header rule, a short rule under section headings, captions, step numbers. No gradient stripes on cards.
- Who's involved lists Public: Yes adopters only. Order: utilities (grid operators, energy suppliers, and bodies acting for them such as ENTSO-E and RCCs), then everyone else; LF Energy members first in each group, checked by organization on lfenergy.org/members; then alphabetical. Logos are trimmed to their visible mark, sized for equal visual weight, and set in evenly filled rows of up to seven. Organizations without a logo are not shown at all.
- Reuse text Alex has already approved in another derivative (image captions, alt text) rather than writing new versions; list any new text for approval.
- No narrow text column alone on a wide page: one-line items go in cards or columns, long prose gets a sidebar (`aside`).
- Deeper content may come from the project's own docs or wiki; record each page used in `SOURCES.md`. Leave out vendor comparisons and personal contact details.
- The footer carries the LF Energy logo and "LF Energy is part of the Linux Foundation."

## Add a new project

1. Copy `sites/powsybl/` to `sites/<project>/` and delete `public/`.
2. Logos: download the horizontal (color and white) and icon SVGs from `lf-energy/artwork/projects/<project>/` into `static/images/`.
3. In `hugo.toml`, set the title, tagline, logo paths, links, and `[params.brand]`. Take colors from the logo SVG's `<style>` block. Check small-text colors for contrast against white (`secondaryText` exists for this).
4. Rewrite `content/` and `data/` from the project's overview in `project-ecosystem` (Messaging and Reference sections only). Record the source commit in `SOURCES.md` and as `sourceCommit` in `hugo.toml`, with `overview` set to the overview's path.
5. Write each page as one Markdown file in sections (see "Pages written as Markdown sections"; copy `sites/opengridfm`), and adapt `EDITING.md`.
6. Run `scripts/check_site.py` and fix what it reports.

## Pages written as Markdown sections

A page can be written top to bottom in plain Markdown instead of a `blocks` list (every page of every site is). Text before the first `##` is the page's lead. Each `## Heading {block="type"}` starts a section shown as that block (types in the table below); a `##` heading without `{block=...}` is ordinary text. Other settings go in the same braces: `{block="cards" columns="2"}`.

Inside a section:

- a paragraph that is only links becomes the section's buttons (`intro`, `cta`, `hero`, `tryit`) or its "more" link (other blocks)
- `### Title {icon="..." meta="..." url="..."}` starts an item: a card, a pipeline step (`label`, `icon`, `url`), a try-it tab (a code block, then a note), a use case (first paragraph, then bullets and sources as `- Type, year: [Title](url)`), or an option in `compare`; `{closing="true"}` marks a `usecases` closing card
- a list is a `steps` block's lines; in a `spotlight`, `- **value**: label` lines are the facts
- `![alt](image.png "caption")` is an `intro` image
- `## Heading {block="aside"}` is a sidebar panel beside the page's text: a list of links, each `- [Label](url) Short description {icon="book"}`, or facts, each `- **Label**: value`
- HTML comments (`<!-- -->`) are notes for editors and are not shown

`##` sections without a block are the page's text; consecutive ones form one reading column, with the sidebar panels beside the first.

On the home page, the `hero` block shows the tagline and description from `hugo.toml`. A page whose sections have no `{block=...}` braces at all keeps working the old way.

## Page building blocks

Any page can list `blocks` in its front matter. Each block's `type` selects a partial in `themes/lfe-project/layouts/_partials/blocks/`:

| type | what it renders | key fields |
|---|---|---|
| `hero` | home page banner | `eyebrow`, `title`, `subtitle`, `image`, `buttons` |
| `intro` | text beside an image | `heading`, `text` (markdown), `image {src, alt, caption}`, `wideImage`, `flip`, `stack` (very wide image: full width under the text) |
| `cards` | grid of cards, optionally linked | `heading`, `intro`, `columns`, `items [{title, text, icon, meta, url, points, more {label, url}}]` (use `more`, not `url`, on cards with `points`) |
| `steps` | numbered list (use cases) | `items [{text, link {label, url}}]` |
| `code` | text beside code snippets | `text`, `snippets [{label, language, code}]`, `buttons` |
| `orgs` | logo wall from `data/organizations.yaml` (`name`, `logo`), in file order | `heading`, `intro` |
| `resources` | links from `data/resources.yaml`, newest first (entries: `title`, `url`, `type`, `date`, `venue`, `note`, `featured`, `yearOnly`) | `featured`, `limit`, `groupByType` |
| `video` | YouTube playlist or video | `playlist` or `video` |
| `cta` | colored call-to-action band | `heading`, `text`, `buttons` |
| `usecases` | numbered use-case cards, two columns, with linked evidence | `items [{title, text, detail, evidence [{type, year, title, url}]}]`, `closing {title, text, link}` |
| `spotlight` | featured deployment: story beside key facts | `eyebrow`, `heading`, `text`, `facts [{value, label}]`, `links`, `logo` |
| `compare` | side-by-side options with benefits and trade-offs | `items [{title, text, pros, cons}]` |
| `facts` | columns of short labelled lists | `items [{title, icon, points}]` |
| `pipeline` | "how it works": a dark band of connected steps, left to right (three to five) | `heading`, `intro`, `items [{label, title, text, icon, url}]`, `link` |
| `tryit` | text beside a terminal-style panel with tabs and a copy button | `heading`, `text`, `buttons`, `tabs [{label, language, code, note, link}]` |

Every block also takes `heading`, `link {label, url}`, `id` (anchor), and `tint` (override the alternating background).
`intro` also takes `statement: true`: the first sentence of `text` is set large as the section's headline and the rest sits beside it in smaller type. The text itself is unchanged, so a verbatim Long description still passes the checker.
`texture = true` in a site's `[params]` draws a faint grid-network pattern (buses, lines, substations) behind the home banner, page banners, pipeline, and call-to-action bands. Off by default.

The older way, still supported by the theme but no longer used by any site: a `blocks` list in a page's front matter, with the fields below, and items read from per-item files with `from: capabilities` or `from: use-cases`. `cards`, `steps`, and `usecases` can take their items from a content folder instead of `items`: `from: capabilities` or `from: use-cases`. Each Markdown file in the folder is one item: front matter `title`, `weight` (order), and optional `icon`, `group`, and `show` (`home` or `page`, to show an item in one place only); the first paragraph of the body is the short text, and anything after it (bullets, a detail paragraph, sources as `- Type, year: [Title](url)`, a final link) appears only on the section's own page. Block options: `detail: true` on `cards` shows that detail; `group:` filters `steps` and `usecases`; `titles: true` on `steps` starts each line with the item's title. The folder's `_index.md` sets `cascade` so the item files get no pages of their own. Edit capabilities and use cases there, not in block YAML: maintainers edit them as plain Markdown, and the home page and detail page can't drift apart.
Card icons: exchange, analysis, optimize, simulation, diagram, code, chat, mail, calendar, book, shield, users, link, chart.
Markdown body text renders above the blocks on inner pages. Give a page with a markdown body an `aside` (panels of `links [{label, text, url, icon}]` or `facts [{label, value}]`) so the reading column has a sidebar beside it rather than empty space.
Buttons that link to github.com get the GitHub mark automatically.
