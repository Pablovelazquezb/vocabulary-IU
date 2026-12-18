"""Board contract, geometry, terminology and image header tests."""

import json
import struct
import unittest

from scripts.validate_board import SCHEMA, image_info, validate_board


class BoardTests(unittest.TestCase):
    def setUp(self):
        self.slider = {
            "id": "duration", "parentId": None, "name": "Slider", "category": "controls",
            "description": "Sets the duration in minutes.",
            "bounds": {"x": 0, "y": 10, "width": 100, "height": 20},
        }
        self.thumb = {
            "id": "thumb", "parentId": "duration", "name": "Slider Thumb", "category": "controls",
            "description": "Indicates the current duration.",
            "bounds": {"x": 27.5, "y": 10, "width": 20, "height": 20},
            "shape": {"type": "ellipse"},
        }
        self.board = {
            "version": 1, "title": "Training", "initialSelection": "thumb",
            "image": {"width": 100, "height": 40, "alt": "Duration picker"},
            "categories": [{"id": "controls", "name": "Controls"}],
            "elements": [self.thumb, self.slider],
        }

    def assert_invalid(self, expected):
        errors, _ = validate_board(self.board)
        self.assertIn(expected, "\n".join(errors))

    def test_forward_parent_reference_and_fractional_bounds(self):
        self.assertEqual(validate_board(self.board), ([], []))
        # The same term can belong to two roots at different positions.
        self.board["elements"].append({
            **self.slider, "id": "intensity",
            "bounds": {"x": 0, "y": 30, "width": 100, "height": 10},
        })
        self.assertEqual(validate_board(self.board), ([], []))

    def test_strict_fields_and_types(self):
        for updates, field in [
            ({"id": "Bad ID"}, "id"), ({"category": "unknown"}, "category"),
            ({"aliases": ["Knob", "Knob"]}, "aliases"), ({"notes": [{}]}, "notes"),
            ({"description": " "}, "description"), ({"name": "a" * 121}, "name"),
            ({"extra": True}, "extra"), ({"confidence": True}, "confidence"),
            ({"confidence": 1.1}, "confidence"), ({"confidence": float("nan")}, "confidence"),
            ({"shape": {"type": "triangle"}}, "shape.type"),
            ({"shape": {"type": "rect", "points": [[0, 0], [1, 0], [1, 1]]}}, "points"),
        ]:
            with self.subTest(changes=updates):
                self.board["elements"][0] = {**self.thumb, **updates}
                self.assert_invalid(field)
        self.board["elements"][0].pop("parentId")
        self.assert_invalid("parentId")

    def test_category_and_selection_integrity(self):
        self.board["initialSelection"] = "absent"
        self.board["categories"].append({"id": "layout", "name": "Layout"})
        self.assert_invalid("initialSelection")
        self.assert_invalid("empty category")
        self.board["categories"].append(self.board["categories"][0])
        self.assert_invalid("duplicate category ID")

    def test_local_image_paths_only(self):
        for remote in ("https://example.invalid/image.png", "data:image/png;base64,AAAA", "//server/share"):
            self.board["image"]["path"] = remote
            self.assert_invalid("image.path")

    def test_duplicate_ids_and_annotations(self):
        self.board["elements"].append(self.thumb.copy())
        self.assert_invalid("duplicate element ID")
        self.board["elements"][-1]["id"] = "another"
        self.assert_invalid("duplicate annotation")

    def test_missing_parent_cycle_and_root(self):
        self.thumb["parentId"] = "missing"
        self.assert_invalid("unknown parent")
        self.thumb["parentId"] = "duration"
        self.slider["parentId"] = "thumb"
        self.assert_invalid("cycle")
        self.assert_invalid("root")

    def test_depth_limit_counts_root(self):
        self.board["elements"] = [
            {**self.slider, "id": f"level-{i}", "name": f"Level {i}",
             "parentId": f"level-{i-1}" if i else None} for i in range(17)
        ]
        self.board.pop("initialSelection")
        self.assert_invalid("depth")
        self.board["elements"].pop()
        self.assertEqual(validate_board(self.board), ([], []))

    def test_bounds(self):
        for change, expected in [
            ({"x": -1}, "bounds.x"), ({"y": 11}, "outside parent"),
            ({"x": 81}, "outside image"), ({"height": 0}, "bounds.height"),
            ({"width": float("inf")}, "finite"),
        ]:
            with self.subTest(change=change):
                self.board["elements"][0] = {**self.thumb, "bounds": {**self.thumb["bounds"], **change}}
                self.assert_invalid(expected)

    def test_polygon_must_be_simple_and_span_bounds(self):
        a, b, c, d = [27.5, 10], [47.5, 10], [47.5, 30], [27.5, 30]
        self.thumb["shape"] = {"type": "polygon"}
        self.assert_invalid("points")
        for points in [[a, b], [a, b, c, a], [a, c, b, d], [a, b, [48, 30]],
                       [a, b, [35, 25]], [a, b, [35]], [a, [36, 30], b, d]]:
            with self.subTest(points=points):
                self.thumb["shape"]["points"] = points
                self.assert_invalid("points")
        self.thumb["shape"]["points"] = [a, b, [35, 21], c, d]
        self.assertEqual(validate_board(self.board), ([], []))

    def test_vocabulary_is_open_but_rejects_vague_names(self):
        for name in ("Box", "BAR", "button thing", "big blue rectangle", "UI element #3",
                     "Cajita", "una barra", "bolita", "Círculo"):
            with self.subTest(name=name):
                self.thumb["name"] = name
                self.assert_invalid("vague")
        for name in ("Search Box", "Navigation Bar", "Capture Progress Reticle"):
            self.thumb["name"] = name
            self.assertEqual(validate_board(self.board), ([], []))
        self.thumb["name"] = "slider thumb"
        errors, warnings = validate_board(self.board)
        self.assertFalse(errors)
        self.assertTrue(warnings)


class SchemaTests(unittest.TestCase):
    def test_local_references_and_supported_keywords(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        supported = set("""
            $schema $defs $ref title description type const enum additionalProperties
            properties required anyOf if then else minItems maxItems items uniqueItems
            contains minimum maximum exclusiveMinimum pattern minLength maxLength
        """.split())

        def check(rule):
            if rule is False:
                return
            self.assertFalse(set(rule) - supported, "Extend the validator for new schema keywords")
            if "$ref" in rule:
                self.assertIn(rule["$ref"], {"#/$defs/" + key for key in schema["$defs"]})
                self.assertFalse(set(rule) - {"$ref", "description"})
            if rule.get("type") == "object":
                self.assertIs(rule["additionalProperties"], False)
                self.assertLessEqual(set(rule["required"]), rule["properties"].keys())
            for key in ("$defs", "properties"):
                for child in rule.get(key, {}).values():
                    check(child)
            for key in ("items", "contains", "if", "then", "else"):
                if key in rule:
                    check(rule[key])
            for child in rule.get("anyOf", []):
                check(child)

        check(schema)


class ImageHeaderTests(unittest.TestCase):
    def test_intrinsic_dimensions(self):
        width, height = 1025, 513
        # The APP1 payload contains a false frame marker. Skip it by segment length.
        jpeg = b"\xff\xd8\xff\xe1\x00\x06\xff\xc0ab\xff\xc2\x00\x0b\x08"
        png = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
        self.assertEqual(image_info(jpeg + struct.pack(">HH", height, width) + b"\x01\x01\x11\0"),
                         ("image/jpeg", width, height))
        self.assertEqual(image_info(png + struct.pack(">II", width, height)), ("image/png", width, height))
        self.assertEqual(image_info(b"GIF89a" + struct.pack("<HH", width, height)), ("image/gif", width, height))
        for kind, frame in [
            (b"VP8 ", b"\0\0\0\x9d\x01\x2a" + struct.pack("<HH", width, height)),
            (b"VP8L", b"\x2f" + struct.pack("<I", (height - 1) << 14 | (width - 1))),
            (b"VP8X", b"\0" * 4 + (width - 1).to_bytes(3, "little") + (height - 1).to_bytes(3, "little")),
        ]:
            chunk = b"WEBP" + kind + struct.pack("<I", len(frame)) + frame
            data = b"RIFF" + struct.pack("<I", len(chunk)) + chunk
            self.assertEqual(image_info(data), ("image/webp", width, height))

    def test_bad_headers(self):
        for data in (b"<svg/>", b"GIF87a\0\0\1\0", b"\xff\xd8\xff\xe1\x00\xff", b"RIFF1234WEBPVP8X"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                image_info(data)
