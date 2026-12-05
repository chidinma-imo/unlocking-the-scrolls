# Unlocking The Scrolls

A static website (plain HTML, CSS and JavaScript) for GitHub Pages. No build step, no backend, no paid services.

Live site: https://chidinma-imo.github.io/unlocking-the-scrolls/

## Structure
- `index.html`, `studies.html`, `study.html`, `apologetics.html`, `bible-quran.html`, `reflections.html`, `about.html`: the pages.
- `css/style.css`: all styling (brand colours are variables at the top).
- `js/site.js`: shared header/footer, the study library (search and filter) and the study reader.
- `content/studies.json`: the list of studies shown in the library and on the home page.
- `content/studies/*.txt`: the text of each study. Content is kept separate from layout.

## Add a new study
1. Create `content/studies/your-slug.txt` (see the format below).
2. Add an entry to `content/studies.json`:
   `{"slug":"your-slug","title":"…","passage":"Book 1","status":"ongoing","findingsLabel":"In progress"}`
   `status` is `completed` or `ongoing`. Order in the file is the order of the library and of previous/next links.
3. Preview, then commit and push.

### Study file format (one line = one block)
| Line | Result |
|---|---|
| `## Heading` | Main section (appears in the table of contents) |
| `### Heading` | Sub-heading |
| `== Heading` | Part divider (burgundy band) |
| `ref: Genesis 1:3` | Scripture reference label |
| `> “quote”` | Scripture quotation |
| `support:` then `+ Psalm 33:9 \| “text”` lines | Supporting Scriptures box |
| `finding: text` | Highlighted finding |
| `- item` / `1. item` | Bulleted / numbered list |
| `**bold**`, `*italic*` | Inline emphasis |

## Add a new section or article in another area
Copy `apologetics.html`, change the title and text, and add the page to the `NAV` list at the top of `js/site.js`. To publish articles in that section, reuse the study format and library approach.

## Preview locally
Studies are loaded with `fetch`, so open the site through a local server (not by double-clicking):
```
python3 -m http.server 8000
```
then visit http://localhost:8000/

## Deploy
In the repository: Settings → Pages → Deploy from a branch → `main` → `/ (root)`. Every push to `main` republishes the site in a minute or two. All paths are relative, so it works under `/unlocking-the-scrolls/`.
