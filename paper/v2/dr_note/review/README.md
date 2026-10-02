# Review page for the standalone note

Builds `note-review.html`, the page published at
<https://claude.ai/artifact/JNPFZMTs2GU5FVUymJtg95>. It shows `../dr_geodesics.tex` as HTML, with
the math rendered and the `.tex` line number of every paragraph in the margin. On the page, a reader
selects a passage, marks it *Unclear*, *Makes no sense*, *Awkward*, *Remove* or *Other*, and adds a comment. The marks are
stored in the page's database, where Claude reads them and answers them.

## Build

```bash
npm install          # once: KaTeX 0.16.9
node build.mjs       # or: node build.mjs path/to/other.tex
```

Compile the `.tex` first (`latexmk -pdf dr_geodesics.tex` in `..`): the converter takes the numbers of
sections, lemmas, tables and equations from the `.aux` file, so the page matches the PDF.

- `tex2html.mjs`: LaTeX to HTML. It handles the constructs the note uses. An unknown command is printed
  as a warning and left visible on the page.
- `template.html`, `style.css`, `app.js`: the page, the highlighting and the Marks panel.
- Output: `note-review.html` and `blocks.json` (not tracked).

## Publish

Publish `note-review.html` to the existing URL above, so that the marks stay attached to the page. A
publish without that URL creates a new page with no marks.

## The marks

Collection `marks`, one document per mark:

| field | meaning |
|---|---|
| `kind` | `unclear`, `wrong`, `awkward`, `remove` or `other` |
| `note` | the reader's comment |
| `quote` | the marked text, formulas as `$TeX$` |
| `segments` | where the quote sits: block id, `.tex` lines, offsets, text, and 32 characters of context on each side |
| `lines`, `section` | `.tex` line range and section, for finding the passage in the source |
| `status` | `open`, `rewritten`, `answered` or `kept` |
| `reply` | Claude's answer, shown under the mark |
| `build`, `createdAt` | version of the page when the mark was made, and its date |

After a rewrite: rebuild the PDF and the page, publish to the same URL, then set `status` and `reply`
on each handled mark. A mark whose passage was rewritten shows "no longer in the text" and keeps its
reply.
