# How to Add a Project to the Portfolio Website

This document describes **every field** a project has, the exact limits/validation rules for each, and how the content is displayed. Use this as the authoritative reference when adding, editing, or reviewing project data.

Projects are stored in a **PostgreSQL database** (via Drizzle ORM + Vercel Postgres), **not** in content files. Adding a project means either:

1. **Use the admin UI** (recommended): log in at `/admin`, go to **Projects → Create Project**, fill the form. The UI enforces the same validation described below.
2. **Insert directly into the DB** (only if you are scripting/bulk-adding): you must satisfy every rule below, because server actions re-validate on every create/update.

---

## Data Model (source of truth)

Defined in `lib/schema.ts` → `projects` table.

| Field | DB type | Required | Max length | Notes |
|-------|---------|----------|-----------|-------|
| `slug` | varchar(255) | ✅ Yes | 255 chars | URL identifier, **unique**. See slug rules below. |
| `title_en` | varchar(255) | ✅ Yes | 255 chars | English title (card + detail `<h1>`). |
| `description_en` | text | ✅ Yes | unlimited | English short description / subtitle. |
| `body_en` | text | ✅ Yes | unlimited | English full write-up (**Markdown**). |
| `title_tr` | varchar(255) | ✅ Yes | 255 chars | Turkish title. |
| `description_tr` | text | ✅ Yes | unlimited | Turkish short description / subtitle. |
| `body_tr` | text | ✅ Yes | unlimited | Turkish full write-up (**Markdown**). |
| `github_url` | varchar(255) | ❌ No | 255 chars | Valid URL (https). Shown as GitHub icon link. |
| `live_url` | varchar(255) | ❌ No | 255 chars | Valid URL (https). Shown as external-link icon. |
| `thumbnail_url` | varchar(255) | ❌ No | 255 chars | Valid URL to an image. Rendered as 16:9 card thumbnail. |
| `showOnHomepage` | boolean | ✅ Yes | — | If `true`, project appears in the homepage "featured" section. |
| `createdAt` | timestamp | auto | — | Defaults to now; used for ordering (newest first). |

**NOTE:** All three `*_url` fields must be a valid URL **or** an empty string. `http://` and `https://` are both accepted, but always use `https://` for live links.

---

## Validation Rules (enforced by `lib/actions.ts`, zod schema)

These are checked on every create/update via the server action, regardless of entry method.

### slug
- **Required**
- **Minimum 3 characters**
- Must match regex: `^[a-z0-9-]+$` → **lowercase letters, digits, and hyphens only** (no spaces, no uppercase, no underscores, no slashes).
- Must be **unique** across all projects.
- **Examples:** `ai-powered-pdf-translation-tool-ocr`, `nextjs-personal-portfolio`, `m5-forecasting-project`.
- The slug becomes the URL: `https://www.hakanispir.dev/projects/<slug>` (English) and `https://www.hakanispir.dev/<locale>/projects/<slug>` (other locales). Do not change it after the project is live (breaks existing links and SEO).

### title_en / title_tr
- **Required**
- **Max 255 characters**
- Keep concise — this is the card heading and the detail page `<h1>`.

### description_en / description_tr
- **Required**
- No hard length cap, but **keep it short (1–3 sentences)** — it is the card subtitle, truncated to **5 lines** on the project card (`line-clamp-5`), and used as the SEO meta description and Open Graph description. Long descriptions get cut off on cards.

### body_en / body_tr
- **Required**
- No length cap.
- Written in **Markdown** (rendered with `react-markdown` + `remark-gfm`, so GFM tables, task lists, strikethrough, etc. all work).
- Recommended structure (used by existing projects): an `## Overview`, `## Key Features` (bullet list), `## Tech Stack` (bullet list), and optional `## Development Notes`.
- Use `#`/`##` headings, `*`/`-` bullets, `**bold**`, and backtick `` `code` `` inline. Avoid raw HTML.
- Provide **both** `body_en` and `body_tr` — each locale shows only its own body.

### github_url / live_url / thumbnail_url
- **Optional**; blank allowed.
- If provided, **must be a valid URL** (`z.string().url()`).
- **Max 255 characters**.
- `live_url` is where you point to a deployed app (see "Embedding a live project" below).

### showOnHomepage
- Boolean. Set `true` to feature on the homepage.

### tags
- Not a column on `projects` — tags are a **comma-separated string** in the form (e.g. `Python, Machine Learning, OCR`).
- Parsed by splitting on commas, trimming whitespace, and dropping empties.
- Each tag is matched/created in the `tags` table (unique by name, case-insensitive).
- **Tag name max 50 chars** (`tags.name varchar(50)`).
- Tags are shown as badges on the project detail page and used for filtering/search on the `/projects` page.
- Tag hierarchy: a tag may be a **master tag** (`isMasterTag`) with child tags (`parentId`). Adding a project normally uses simple leaf tags; the admin `/admin/tags` page manages the hierarchy.
- **Any number of tags** is allowed per project (no cap in code).

---

## Display Behavior (what the visitor sees)

### Project card (`/projects` list)
- **Thumbnail** (if `thumbnail_url`) as a 16:9 image.
- **Title** (localized).
- **Description** (localized), clamped to 5 lines.
- 6 projects per page, newest first, with tag-filter and search (search matches title + description in both languages).
- Entire card links to `/projects/<slug>`.

### Project detail (`/projects/<slug>`)
- `<h1>` = localized title.
- Subtitle = localized description.
- **Tag badges**.
- **GitHub icon link** if `github_url`.
- **External-link icon** if `live_url`.
- Localized body rendered as Markdown.

### Homepage
- Only projects with `showOnHomepage = true` appear in the featured section.

---

## Embedding a Live Project (e.g. the capstone / M5-forecasting-project)

The project already on Vercel can be linked from its project page by setting **`live_url`** to the deployed URL. There are two working patterns:

1. **Direct link (simplest, zero code):** Set `live_url` to the capstone's Vercel URL (e.g. `https://<your-capstone>.vercel.app`). The project detail page renders an external-link icon that opens the app in a new tab. The URL **does not** appear as `/projects/.../live` — it points to whatever URL you set. This requires no changes to the portfolio code.
   - **This is the recommended approach** — you don't need `/projects/m5-forecasting-project/live` to exist on the portfolio at all; `live_url` just links out to the real deployment.

2. **Path-based proxy (`/projects/<slug>/live`)** — only if you specifically want the app served *under* the portfolio's domain/path:
   - Add a rewrite in `next.config.ts` so the portfolio proxies the capstone's Vercel URL under `/projects/<slug>/live/*`.
   - The capstone project must use **relative asset paths** (or the rewrite must also forward `/_next/static/*`, fonts, etc.), and must not hard-code absolute cross-origin URLs or rely on cookies/headers that conflict with the portfolio's own.
   - Simpler than iframing, but if the capstone uses absolute asset URLs it will break under the path proxy.

3. **iframe embed** — works out of the box but is visually constrained and breaks parent/child navigation; not recommended for a portfolio showcase.

**Recommendation:** use **option 1** — set `live_url` to the deployed Vercel URL. It's the least fragile, requires no code, and keeps the real app at its own URL. Use option 2 only if you insist on serving the app under the portfolio path and control the capstone's asset paths.

---

## Quick Checklist When Adding a Project

- [ ] `slug`: 3+ chars, lowercase + hyphens, unique, kebab-case.
- [ ] `title_en` / `title_tr`: filled, ≤ 255 chars.
- [ ] `description_en` / `description_tr`: filled, 1–3 sentences.
- [ ] `body_en` / `body_tr`: filled, valid Markdown.
- [ ] `github_url` / `live_url` / `thumbnail_url`: valid `https://` URL or empty.
- [ ] `showOnHomepage`: `true`/`false` (default `false`).
- [ ] `tags`: comma-separated, each ≤ 50 chars.
- [ ] Both locales (EN + TR) completed — don't leave one empty.
- [ ] Build + lint pass (`pnpm build`, `pnpm lint`), and the project renders at `/projects/<slug>`.