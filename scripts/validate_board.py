#!/usr/bin/env python3
"""Check the UI Vocabulary Board schema, annotation semantics and local image."""

import argparse
import json
import math
import re
import struct
import sys
import unicodedata
from itertools import islice
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "schemas" / "board.schema.json"
MAX_LEVELS = 16


def _kind(value):
    if isinstance(value, float):
        return "integer" if value.is_integer() else "number"
    return {dict: "object", list: "array", str: "string", bool: "boolean",
            int: "integer", type(None): "null"}[type(value)]


def _schema_errors(value, rule, defs, path="$"):
    """Interpret just the validation keywords used by board.schema.json.

    References are local and only have descriptive siblings. Array uniqueness
    is used on strings only. The root 'contains' rule is checked with the graph
    so that a board with only a cycle gets both relevant diagnostics.
    """
    if rule is False:
        yield f"{path}: not allowed for this shape"
        return
    if "$ref" in rule:
        rule = defs[rule["$ref"].split("/")[-1]]
    if "anyOf" in rule:
        if all(next(_schema_errors(value, sub, defs, path), None) for sub in rule["anyOf"]):
            yield f"{path}: expected a lowercase ID or null"
        return
    expected = rule.get("type")
    actual = _kind(value)
    if expected and expected != actual and (expected, actual) != ("number", "integer"):
        yield f"{path}: expected {expected}, found {actual}"
        return
    if "const" in rule and value != rule["const"]:
        yield f"{path}: expected {rule['const']!r}"
    if "enum" in rule and value not in rule["enum"]:
        yield f"{path}: expected one of {', '.join(rule['enum'])}"
    if actual == "object":
        fields = rule.get("properties", {})
        for key in rule.get("required", []):
            if key not in value:
                yield f"{path}.{key}: required property is missing"
        for key, child in value.items():
            if key in fields:
                yield from _schema_errors(child, fields[key], defs, f"{path}.{key}")
            elif rule.get("additionalProperties") is False:
                yield f"{path}: unknown property {key!r}"
        if "if" in rule:
            branch = "else" if next(_schema_errors(value, rule["if"], defs), None) else "then"
            yield from _schema_errors(value, rule[branch], defs, path)
    elif actual == "array":
        if not rule["minItems"] <= len(value) <= rule["maxItems"]:
            yield f"{path}: expected {rule['minItems']}–{rule['maxItems']} items"
            return
        for i, item in enumerate(value):
            yield from _schema_errors(item, rule["items"], defs, f"{path}[{i}]")
        if rule.get("uniqueItems") and all(isinstance(s, str) for s in value):
            if len(set(value)) != len(value):
                yield f"{path}: duplicate entries"
    elif actual == "string":
        if not rule.get("minLength", 0) <= len(value) <= rule.get("maxLength", len(value)):
            yield f"{path}: expected 1–{rule['maxLength']} characters"
        elif "pattern" in rule and not re.search(rule["pattern"], value):
            reason = "use a lowercase kebab-case ID" if value.strip() else "expected nonblank text"
            yield f"{path}: {reason}"
        elif value != value.strip() or re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff]", value):
            yield f"{path}: remove surrounding whitespace or invalid control characters"
    elif actual in ("integer", "number"):
        if isinstance(value, float) and not math.isfinite(value):
            yield f"{path}: expected a finite number"
        elif "minimum" in rule and value < rule["minimum"]:
            yield f"{path}: expected >= {rule['minimum']}"
        elif "exclusiveMinimum" in rule and value <= rule["exclusiveMinimum"]:
            yield f"{path}: expected > {rule['exclusiveMinimum']}"
        elif "maximum" in rule and value > rule["maximum"]:
            yield f"{path}: expected <= {rule['maximum']}"


def _edges(bounds):
    x, y = bounds["x"], bounds["y"]
    return x, y, x + bounds["width"], y + bounds["height"]


def _equal(a, b):
    # Allow floating-point roundoff from adding fractional source pixels.
    return math.isclose(a, b, rel_tol=1e-15, abs_tol=1e-12)


def _inside(child, outer):
    left, top, right, bottom = _edges(child)
    x, y, end_x, end_y = _edges(outer)
    return (left >= x and top >= y and
            (right <= end_x or _equal(right, end_x)) and
            (bottom <= end_y or _equal(bottom, end_y)))


def _cross(a, b, p):
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def _intersect(a, b, c, d):
    for i in (0, 1):
        if max(a[i], b[i]) < min(c[i], d[i]) or max(c[i], d[i]) < min(a[i], b[i]):
            return False
    return _cross(a, b, c) * _cross(a, b, d) <= 0 and _cross(c, d, a) * _cross(c, d, b) <= 0


def _polygon_error(points, bounds):
    if len(set(map(tuple, points))) != len(points):
        return "duplicate polygon points (the closing edge is implicit)"
    xs, ys = zip(*points)
    extent = min(xs), min(ys), max(xs), max(ys)
    if not all(map(_equal, extent, _edges(bounds))):
        return "polygon points must be within and span the element bounds"
    segments = list(zip(points, points[1:] + points[:1]))
    if sum(_cross(points[0], a, b) for a, b in segments) == 0:
        return "polygon has zero area or crossing edges"
    for i, (a, b) in enumerate(segments):
        for j in range(i + 2, len(segments)):
            if i == 0 and j == len(segments) - 1:
                continue  # Adjacent edges share a vertex.
            if _intersect(a, b, *segments[j]):
                return "polygon has intersecting edges"
    return None


def _normalized(name):
    return " ".join(re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", name).casefold()))


# Reject placeholder prose and names based only on appearance. This is an
# open vocabulary: canonical terms like Search Box and Tab Bar remain valid.
_VAGUE = re.compile(
    r"(?:(?:a|the|some|this|that|big|small|large|tiny|long|wide|thin|thick|round|rounded|"
    r"top|bottom|left|right|middle|center|upper|lower|white|black|grey|gray|red|green|"
    r"blue|yellow|pink|purple|orange|dark|light|colored|ui|generic|random|unknown|"
    r"un|una|unos|unas|el|la|los|las|grande|pequeno|pequena|chico|chica|rojo|roja|azul|"
    r"verde|negro|negra|blanco|blanca|arriba|abajo|izquierda|derecha|centro|superior|inferior) )*"
    r"(?:box|bar|circle|rectangle|square|shape|thing|thingy|stuff|area|part|item|object|"
    r"element|component|widget|container|unknown|untitled|unnamed|placeholder|misc|"
    r"caja|cajita|barra|barrita|bola|bolita|circulo|cuadro|rectangulo|cuadrado|forma|"
    r"cosa|cosita|coso|elemento|componente|contenedor|parte|objeto|articulo|pieza|"
    r"miscelaneo|miscelanea)(?: \d+)?"
)


def _check_tree(elements, errors):
    if not any(e["parentId"] is None for e in elements.values()):
        errors.append("$.elements: at least one root with parentId null is required")
    for key, node in elements.items():
        parent = node["parentId"]
        if parent is None:
            continue
        if parent not in elements:
            errors.append(f"{key}.parentId: unknown parent {parent!r}")
            continue
        if not _inside(node["bounds"], elements[parent]["bounds"]):
            errors.append(f"{key}.bounds: outside parent {parent!r}")
        seen = {key}
        while parent in elements:
            if parent in seen:
                errors.append(f"{key}.parentId: cycle through {parent!r}")
                break
            seen.add(parent)
            if len(seen) > MAX_LEVELS:
                errors.append(f"{key}.parentId: depth exceeds {MAX_LEVELS} levels")
                break
            parent = elements[parent]["parentId"]


def validate_board(board):
    """Return (errors, warnings) for parsed JSON, independent of the filesystem image."""
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    errors = list(islice(_schema_errors(board, schema, schema["$defs"]), 50))
    warnings = []
    if errors:
        return errors, warnings

    if "path" in board["image"]:
        try:
            _local_path(board["image"]["path"])
        except ValueError as exc:
            errors.append(f"$.image.path: {exc}")

    categories, names = set(), set()
    for i, category in enumerate(board["categories"]):
        key, name = category["id"], _normalized(category["name"])
        if key in categories:
            errors.append(f"$.categories[{i}].id: duplicate category ID {key!r}")
        if not name or name in names:
            errors.append(f"$.categories[{i}].name: empty or duplicate category name")
        categories.add(key)
        names.add(name)

    frame = {"x": 0, "y": 0, **board["image"]}
    elements, used, regions = {}, set(), set()
    for i, element in enumerate(board["elements"]):
        key, category = element["id"], element["category"]
        if key in elements:
            errors.append(f"$.elements[{i}].id: duplicate element ID {key!r}")
        elements[key] = element
        if category not in categories:
            errors.append(f"{key}.category: unknown category {category!r}")
        used.add(category)

        name = _normalized(element["name"])
        loose_name = "".join(char for char in unicodedata.normalize("NFD", name)
                             if not unicodedata.combining(char))
        if (not name or name.isnumeric() or _VAGUE.fullmatch(loose_name) or
                re.search(r"\b(?:thing|thingy|stuff|something|whatever)(?: \d+)?$", loose_name)):
            errors.append(f"{key}.name: vague term {element['name']!r}, use a technical UI name")
        elif element["name"].islower():
            warnings.append(f"{key}.name: check canonical capitalization of {element['name']!r}")
        aliases = [_normalized(alias) for alias in element.get("aliases", [])]
        if len(set([name, *aliases])) != len(aliases) + 1:
            warnings.append(f"{key}.aliases: redundant alias")

        bounds = element["bounds"]
        if not _inside(bounds, frame):
            errors.append(f"{key}.bounds: outside image dimensions")
        shape = element.get("shape", {})
        region = (name, _edges(bounds), shape.get("type", "rect"), tuple(map(tuple, shape.get("points", []))))
        if region in regions:
            errors.append(f"{key}.bounds: duplicate annotation with the same name and geometry")
        regions.add(region)
        if shape.get("type") == "polygon":
            issue = _polygon_error(shape["points"], bounds)
            if issue:
                errors.append(f"{key}.shape.points: {issue}")

    for key in sorted(categories - used):
        errors.append(f"$.categories: empty category {key!r}")
    if "initialSelection" in board and board["initialSelection"] not in elements:
        errors.append("$.initialSelection: unknown element ID")
    _check_tree(elements, errors)
    return errors, warnings


def _jpeg_size(data):
    """Skip length-prefixed metadata segments to the first start-of-frame."""
    i = 2
    while i + 3 < len(data) and data[i] == 0xFF:
        i += 1
        while i < len(data) and data[i] == 0xFF:
            i += 1
        if i + 3 > len(data):
            break
        marker = data[i]
        i += 1
        if marker in (0xDA, 0xD9):  # Start of scan or end of image
            break
        if marker == 0x01 or 0xD0 <= marker <= 0xD8:
            continue
        length = struct.unpack_from(">H", data, i)[0]
        if length < 2 or i + length > len(data):
            break
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            if length < 8:
                break
            height, width = struct.unpack_from(">HH", data, i + 3)
            return width, height
        i += length
    raise ValueError("invalid JPEG: missing or truncated start-of-frame segment")


def _webp_size(data):
    kind = data[12:16]
    if kind == b"VP8X" and len(data) >= 30:
        return int.from_bytes(data[24:27], "little") + 1, int.from_bytes(data[27:30], "little") + 1
    if kind == b"VP8L" and len(data) >= 25 and data[20] == 0x2F:
        bits = struct.unpack_from("<I", data, 21)[0]
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    if kind == b"VP8 " and len(data) >= 30 and data[23:26] == b"\x9d\x01\x2a":
        width, height = struct.unpack_from("<HH", data, 26)
        return width & 0x3FFF, height & 0x3FFF
    raise ValueError("invalid WebP: unrecognized or truncated frame header")


def image_info(data):
    """Return (MIME type, width, height) from raster headers, without decoding pixels."""
    if data.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR") and len(data) >= 24:
        mime = "image/png"
        width, height = struct.unpack_from(">II", data, 16)
    elif data.startswith((b"GIF87a", b"GIF89a")) and len(data) >= 10:
        mime = "image/gif"
        width, height = struct.unpack_from("<HH", data, 6)
    elif data.startswith(b"\xff\xd8"):
        mime = "image/jpeg"
        width, height = _jpeg_size(data)
    elif data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        mime = "image/webp"
        width, height = _webp_size(data)
    else:
        raise ValueError("unsupported or truncated image, expected PNG, JPEG, WebP or GIF")
    if width == 0 or height == 0:
        raise ValueError("invalid zero image dimension")
    return mime, width, height


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def _nonfinite(value):
    raise ValueError(f"invalid JSON number {value}")


def _local_path(raw):
    raw = str(raw)
    path = Path(raw)
    if (raw.replace("\\", "/").startswith("//") or
            (re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", raw) and not path.drive)):
        raise ValueError("image must be a local file path, not a URL or network path")
    return path


def load_inputs(board_path, image_override=None, *, require_image=False):
    """Validate exactly the bytes the builder will use. JSON paths are board-relative."""
    board = json.loads(board_path.read_text(encoding="utf-8-sig"),
                       object_pairs_hook=_unique_object, parse_constant=_nonfinite)
    errors, warnings = validate_board(board)
    if errors:
        raise ValueError("\n".join(errors))
    image = board["image"]
    if image_override is not None:
        path = _local_path(image_override)
    elif "path" in image:
        path = board_path.parent / image["path"]
    elif require_image:
        raise ValueError("missing image: supply --image or set image.path")
    else:
        warnings.append("no image path, validated against declared dimensions only")
        return board, None, None, None, warnings

    if not path.is_file():
        raise ValueError(f"image file not found or not a regular file: {path}")
    data = path.read_bytes()
    mime, width, height = image_info(data)
    if (width, height) != (image["width"], image["height"]):
        raise ValueError(f"image dimensions mismatch: {path} is {width}×{height}, "
                         f"board declares {image['width']}×{image['height']}")
    return board, path, data, mime, warnings


def report(args, board=None, warnings=(), *, output=None, error=None):
    """Use a common human or machine-readable result for both commands."""
    errors = str(error).splitlines() if error is not None else []
    summary = {"ok": not errors, "errors": errors, "warnings": warnings}
    if board is not None:
        summary.update(elements=len(board["elements"]), categories=len(board["categories"]),
                       width=board["image"]["width"], height=board["image"]["height"])
    if output is not None:
        summary["output"] = str(output)
    if args.json:
        print(json.dumps(summary))
    else:
        for issue in errors:
            print(f"Error: {issue}", file=sys.stderr)
        for issue in warnings:
            print(f"Warning: {issue}", file=sys.stderr)
        if not errors:
            label = f"Wrote {output}" if output else f"Valid board {args.board}"
            print(f"{label} • {summary['elements']} elements • {summary['categories']} categories "
                  f"• {summary['width']}×{summary['height']} px")
    return int(bool(errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", type=Path, help="board JSON file")
    parser.add_argument("--image", help="local screenshot path, overriding image.path")
    parser.add_argument("--json", action="store_true", help="emit a JSON summary")
    args = parser.parse_args()
    try:
        board, _, _, _, warnings = load_inputs(args.board, args.image)
    except (ValueError, OSError, RecursionError) as exc:
        return report(args, error=exc)
    return report(args, board, warnings)


if __name__ == "__main__":
    sys.exit(main())
