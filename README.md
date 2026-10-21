# LF Energy project sites

Markdown-based marketing sites for LF Energy projects, built with [Hugo](https://gohugo.io/) (extended, v0.146 or later).
One shared theme, one folder per project.

```
themes/lfe-project/   shared theme: layouts, block partials, CSS
sites/<project>/      one project's site
  hugo.toml           name, logo, brand colors, menus, footer links
  content/*.md        pages (markdown body + optional `blocks` in front matter)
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

## Add a new project

1. Copy `sites/powsybl/` to `sites/<project>/` and delete `public/`.
2. Logos: download the horizontal (color and white) and icon SVGs from `lf-energy/artwork/projects/<project>/` into `static/images/`.
3. In `hugo.toml`, set the title, tagline, logo paths, links, and `[params.brand]`. Take colors from the logo SVG's `<style>` block. Check small-text colors for contrast against white (`secondaryText` exists for this).
4. Rewrite `content/` and `data/` from the project's overview in `project-ecosystem` (Messaging and Reference sections only), and record the source commit in `SOURCES.md`.

## Page building blocks

Any page can list `blocks` in its front matter. Each block's `type` selects a partial in `themes/lfe-project/layouts/_partials/blocks/`:

| type | what it renders | key fields |
|---|---|---|
| `hero` | home page banner | `eyebrow`, `title`, `subtitle`, `image`, `buttons` |
| `intro` | text beside an image | `heading`, `text` (markdown), `image {src, alt, caption}` |
| `cards` | grid of cards, optionally linked | `heading`, `intro`, `columns`, `items [{title, text, icon, meta, url}]` |
| `steps` | numbered list (use cases) | `items [{text, link {label, url}}]` |
| `code` | text beside code snippets | `text`, `snippets [{label, language, code}]`, `buttons` |
| `orgs` | organizations from `data/organizations.yaml` | `heading`, `intro` |
| `resources` | links from `data/resources.yaml`, newest first (entries: `title`, `url`, `type`, `date`, `venue`, `note`, `featured`, `yearOnly`) | `featured`, `limit`, `groupByType` |
| `video` | YouTube playlist or video | `playlist` or `video` |
| `cta` | colored call-to-action band | `heading`, `text`, `buttons` |

Every block also takes `heading`, `link {label, url}`, `id` (anchor), and `tint` (override the alternating background).
Card icons: exchange, analysis, optimize, simulation, diagram, code, chat, mail, calendar, book, shield, users, link, chart.
Markdown body text renders above the blocks on inner pages.
