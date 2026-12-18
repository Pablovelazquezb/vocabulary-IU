#!/usr/bin/env python3
"""Build one offline HTML vocabulary board from validated JSON and a local image."""

import argparse
import base64
import json
import re
import sys
import tempfile
from pathlib import Path

if __package__:
    from . import validate_board as validator
else:
    import validate_board as validator

TEMPLATE = validator.ROOT / "templates" / "viewer.html"


def render_html(board, image_data, mime):
    """Embed data as inert script text without interpreting it as template syntax."""
    template = TEMPLATE.read_text(encoding="utf-8")
    # Avoid disclosing local paths in the shared document.
    image = {key: value for key, value in board["image"].items() if key != "path"}
    data = json.dumps({**board, "image": image}, separators=(",", ":"), allow_nan=False)
    data = data.replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    replacements = {
        "__UVB_BOARD_JSON__": data,
        "__UVB_IMAGE_DATA__": f"data:{mime};base64,{base64.b64encode(image_data).decode('ascii')}",
    }
    for marker in replacements:
        if template.count(marker) != 1:
            raise ValueError(f"{TEMPLATE} must contain exactly one {marker} marker")
    # A single pass keeps even literal marker names in annotation text intact.
    return re.sub("|".join(replacements), lambda match: replacements[match[0]], template)


def write_html(output, html, inputs):
    """Replace the destination only after the entire document has been written."""
    if output.exists() and any(output.samefile(path) for path in inputs):
        raise ValueError("output would overwrite a board input or skill resource")
    if output.exists() and not output.is_file():
        raise ValueError(f"output is not a regular file: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    stream = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                         dir=output.parent, delete=False)
    temp = Path(stream.name)
    try:
        with stream:
            stream.write(html)
        temp.replace(output)
    finally:
        temp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--board", type=Path, required=True, help="board JSON file")
    parser.add_argument("--image", help="local screenshot path, overriding image.path")
    parser.add_argument("--out", type=Path, help="output file (default: board path with .html extension)")
    parser.add_argument("--json", action="store_true", help="emit a JSON summary")
    args = parser.parse_args()
    try:
        board, path, data, mime, warnings = validator.load_inputs(args.board, args.image, require_image=True)
        output = args.out or args.board.with_suffix(".html")
        html = render_html(board, data, mime)
        write_html(output, html, (args.board, path, TEMPLATE, validator.SCHEMA,
                                  Path(__file__), Path(validator.__file__)))
    except (ValueError, OSError, RecursionError) as exc:
        return validator.report(args, error=exc)
    return validator.report(args, board, warnings, output=output)


if __name__ == "__main__":
    sys.exit(main())
