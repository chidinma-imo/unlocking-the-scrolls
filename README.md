# Unlocking The Scrolls

A static website (plain HTML, CSS, a little JavaScript) for GitHub Pages. Every page is complete HTML, so it shows fully even on a slow connection and works without JavaScript. No backend, no paid services.

Live site: https://chidinma-imo.github.io/unlocking-the-scrolls/

## What is where
- `*.html`: the finished pages. These are generated; don't edit them by hand.
- `build.py`: generates every page from the content files.
- `content/studies.json`: the list of studies (title, passage, status).
- `content/studies/*.txt`: the text of each study.
- `css/style.css`: the design (brand colours at the top). `js/site.js`: optional library search.

## Add a new study
1. Create `content/studies/your-slug.txt` (format below).
2. Add it to `content/studies.json`: `{"slug":"your-slug","title":"…","passage":"Book 1","status":"ongoing","findingsLabel":"In progress"}` (`status` is `completed` or `ongoing`).
3. Run `python3 build.py`. This rewrites the pages, including `study-your-slug.html`.
4. Upload/commit the changed files.

### Study file format (one line = one block)
`## Heading` main section (in contents) · `### Heading` sub-heading · `== Heading` part divider · `ref: Genesis 1:3` reference label · `> “quote”` Scripture quotation · `support:` then `+ Psalm 33:9 | “text”` lines · `finding: text` · `- item` / `1. item` lists · `**bold**` `*italic*`

## Add a new section
Add the page to `NAV` and a page call in `build.py`, then run it.

## Preview
Open `index.html` in a browser. No server needed.

## Deploy
Repository → Settings → Pages → Deploy from a branch → `main` → `/ (root)`. Each push republishes in a minute or two.
