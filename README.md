# ui-vocabulary-board

Turn a screenshot into a searchable interface map. Hover the circular handle on a slider to learn its name, **Slider Thumb**. Click it to copy an implementation prompt with its path, bounds, state and suggested properties.

A coding agent inspects the image and writes the annotations. Two Python scripts validate and package them. The result is **one offline HTML file** that opens directly from disk, with the original image, SVG regions and viewer embedded. No server, package installation or network access is needed to build or view a board.

[![Ridgeway Loop board with the Segmented Control highlighted between its term index and inspector](examples/preview.png)](examples/sample-board.html)

## Try the demo

Download [sample-board.html](examples/sample-board.html) using GitHub’s **Download raw file** action and open it in a browser with JavaScript enabled. The file works on its own. To reproduce it locally, run this from the repository root with Python 3.11 or newer.

```sh
python3 scripts/build_board.py --board examples/sample-board.json
```

Open `examples/sample-board.html`. Search for **knob**, select **Slider Thumb**, then press `P` to inspect its enclosing hit area. The search clears to reveal the parent. Toggle **Outlines** to see how the 37 regions fit together.

The [source screenshot](examples/sample-ui.png) shows a trail booking sheet at 804 × 1748 px. Its [editable board](examples/sample-board.json) includes the three departure-time options, a separate focus ring, overlapping slider parts and the system safe area.

## Install as an Agent Skill

Copy this repository into a directory named `ui-vocabulary-board` under your agent’s skills directory. Keep [SKILL.md](SKILL.md) directly inside that directory with `references/`, `schemas/`, `scripts/`, `templates/` and `examples/` alongside it. Exclude Git metadata when copying into another repository.

| Host | Project location |
| --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/ui-vocabulary-board/` |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/ui-vocabulary-board/` |
| [Cursor](https://cursor.com/docs/context/skills) | `.cursor/skills/ui-vocabulary-board/` |

For example, install a personal copy for Codex from the remote with Git.

```sh
git clone https://github.com/PablovelazquezB/vocabulary-IU.git "$HOME/.agents/skills/ui-vocabulary-board"
```

For another host, use its skill directory or point the agent directly at `SKILL.md`. Give it access to the local screenshot, a way to inspect images and a Python interpreter. Try a request like this.

> Use ui-vocabulary-board on booking.png. Label the screen and its component parts, including the slider and sheet. Distinguish observed states from implementation suggestions. Give me a single offline booking.html.

## How a board is made

1. **Inspect.** The agent reads the [taxonomy](references/ui-vocabulary-taxonomy.md) and [JSON Schema](schemas/board.schema.json), measures the original pixels and identifies each instance in context. You can also author the JSON by hand.
2. **Describe.** Group terms by category. Connect each instance to its nearest enclosing component with `parentId`. A thumb can extend beyond its track, so a Slider often owns both.
3. **Check.** The validator interprets the schema keywords used here and checks graph integrity, geometry, naming and image headers. A passing result establishes structural consistency. Review the terminology and alignment against the screenshot.
4. **Package.** The builder reruns validation, escapes the JSON for an inert data block, embeds the image as a data URI and atomically writes the [viewer](templates/viewer.html). The browser draws the overlay using the same rectangle as the image.

### Board format

This minimal board works with the sample PNG. Save it alongside that image to try a one-region build.

```json
{
  "version": 1,
  "title": "Trail booking",
  "image": {
    "path": "sample-ui.png",
    "width": 804,
    "height": 1748,
    "alt": "A trail booking sheet with time and target pace controls."
  },
  "categories": [{"id": "layout", "name": "Layout"}],
  "elements": [{
    "id": "booking",
    "parentId": null,
    "name": "Screen",
    "category": "layout",
    "description": "The reservation view for Ridgeway Loop.",
    "bounds": {"x": 0, "y": 0, "width": 804, "height": 1748}
  }]
}
```

| Field | Contract |
| --- | --- |
| `version`, `title` | Version `1` and a short screen name. Optional `description` adds context. Optional `initialSelection` names the element ID shown on open. |
| `image` | Required integer `width` and `height` in source pixels and a descriptive `alt`. Supply a local `path` here or pass `--image`. |
| `categories` | 1–100 ordered `id` and `name` pairs. Each group must be used. |
| `elements` | 1–2,000 annotations in reading order. Each has a unique lowercase kebab-case `id`, explicit `parentId`, canonical `name`, `category` ID, `description` and `bounds`. Use `null` for roots. Depth is limited to 16 levels. |
| `bounds` | Absolute `x` and `y` measured right and down from the image’s top-left corner. Positive `width` and `height`. Fractional pixels are allowed. Child rectangles must fit inside their parent rectangle, allowing only floating-point roundoff. |
| `shape` | Defaults to `{"type":"rect"}`. An `ellipse` fits inside the bounds. A `polygon` also needs 3–128 distinct `[x,y]` pairs in `points`. Trace a simple perimeter spanning the bounds. The viewer closes the final edge. |
| Optional details | `aliases`, `suggestedProperties` and `notes` are arrays of strings. Use `state` and `purpose` for context and `confidence` between 0 and 1 for uncertain identifications. |

The format rejects unknown fields. Several instances can share a name. The index shows their IDs to distinguish them. If regions overlap, hit testing prefers greater depth, then smaller shape area, then the later entry in `elements`. Every ancestor remains accessible in the index and hierarchy.

### Vocabulary

The [218-term reference](references/ui-vocabulary-taxonomy.md) covers 16 categories spanning web and SaaS, iOS and Android, desktop, accessibility, motion, design systems and game HUDs. Each row connects a canonical name to a definition, aliases and distinctions that matter when annotating.

Use the visible role as evidence. An arrow on a row can be a **Disclosure Indicator**. An arrow following a button label can be a **Trailing Icon**. Recognized domain-specific terms are welcome. The validator rejects vague labels such as “big blue box”, “button thing”, “barra” and “bolita”, and warns about lowercase names and redundant aliases. Document any proposed behavior or inferred touch area explicitly.

## Viewer controls

| Action | Mouse, touch or keyboard |
| --- | --- |
| Inspect | Hover a region or term to highlight its counterpart. Select a row to pin it. The inspector keeps the current selection while you preview other targets. |
| Copy | Click the image region, press `C` for the selection or use **Copy snippet**. The code icon opens a text preview. On touch, tap to select and then **Copy**. |
| Search | Press `/`. The index and hit regions filter together by term, ID, category name, state and alias, ignoring case and accents. `Esc` clears the search or dismisses a dialog. |
| Navigate | Use ↑ and ↓ within the index and Enter to select. `[` and `]` step through matches. Choose an ancestor in the breadcrumb, `P` for parent or `R` for root. Selecting a filtered-out ancestor clears the filter. |
| Zoom and pan | Use `+`, `−`, the wheel or toolbar. `0` fits the image. 100% means fit. Drag to pan when zoomed, or focus the canvas and use the arrow keys. |
| See all | `O` toggles matching outlines. `?` shows the shortcut guide. On small screens open **Terms** or tap the inspector strip for details. |

### Example clipboard text

Click the pace handle to copy this snippet.

```text
Implement the Slider Thumb in “Ridgeway Loop · Trail booking”.
Path: Screen > Bottom Sheet > Slider > Touch Target / Hit Area > Slider Thumb
Region: pace-thumb (Controls)
Source: 804 × 1748 px. Bounds: x=376, y=1340, width=52, height=52 px (ellipse).
The circular handle marks the midpoint of the pace range.
State: Midpoint
Purpose: Drag to change the target pace.
Suggested properties:
- 26 pt diameter
- 5 pt indigo border
- White centre
- Clamp centre to rail endpoints
```

## Command reference

```sh
python3 scripts/validate_board.py examples/sample-board.json
python3 scripts/validate_board.py examples/sample-board.json --image examples/sample-ui.png --json
python3 scripts/build_board.py --board examples/sample-board.json --out review.html --json
```

| Option | Meaning |
| --- | --- |
| Validator `BOARD` / builder `--board BOARD` | Input UTF-8 JSON. Scripts locate the bundled schema and template relative to their own files, even when invoked from another directory. |
| `--image FILE` | Override `image.path`. CLI paths resolve against the working directory. A relative path in JSON resolves against that JSON file. Supported raster headers are PNG, JPEG, GIF and WebP. URLs are rejected. |
| `--out FILE` | Builder only. Defaults to the input path with its extension replaced by `.html`. Creates missing parent directories and replaces an existing output on success. |
| `--json` | Emit a machine-readable summary including `ok`, `errors` and `warnings`. Successful runs include dimensions, counts and, for builds, the output path. |

Both commands accept `--help`. Exit status `0` means success, `1` means a data or file error, and `2` indicates invalid command-line usage. Validation without either image path warns and uses the declared dimensions. Building always requires a readable local image.

**Before sharing**, check the source path and redact private content. The builder omits `image.path` from the HTML but embeds the original bytes, including any image metadata. Review annotations and copied prompts from unfamiliar sources. The viewer uses a restrictive content security policy and inserts board text through DOM text APIs.

## Troubleshooting

| Symptom | Resolution |
| --- | --- |
| “Generate a board” appears | You opened the template. Open the output HTML or build the demo. |
| An image fails to load or measurements drift | Use a still image with rotation baked in. Check the original dimensions and crop. Header checks cannot diagnose all corrupt raster data. Rescale preview coordinates before rebuilding. |
| A parent is hard to target | Select its child, then use **Parent** or the breadcrumb. Search the index for the parent’s name to isolate it. |
| A region disappears | Clear the search and check its shape and category. Turn on **Outlines** to identify gaps or overlaps. |
| Clipboard access is denied on `file://` | The viewer tries a second copy method and presents selected text for manual copying if both fail. Use Ctrl+C, ⌘C or the touch menu. |

## Verification

```sh
python3 -m unittest discover -s tests -v
```

The standard-library suite checks schema consistency, graph and shape errors, vocabulary, image headers, CLI behavior, safe embedding and reproducibility of the checked-in HTML. Rebuild the example whenever the template or demo inputs change. GitHub Actions runs the suite on Python 3.11, 3.12 and 3.13.

Run the optional browser checks with a local Chromium executable, for example `python3 tests/viewer_smoke.py google-chrome`. They synthesize pointer events and capture clipboard writes in memory. For a release check, open the demo offline, drag at high zoom, verify that tapping selects without copying, then copy and paste a snippet into a text editor. Test the manual-copy dialog with clipboard access blocked.

## License

[MIT](LICENSE) · Copyright 2026 Pablo Velázquez.
