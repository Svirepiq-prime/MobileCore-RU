import json
import re
import unittest
from pathlib import Path

MAIN = Path(__file__).resolve().parents[2] / "app/src/main"


class LocalizationTest(unittest.TestCase):
    def catalog(self, language):
        rows = (MAIN / f"assets/interface/{language}.tsv").read_text().splitlines()
        result = {}
        for row in rows:
            key, value = row.split("\t")
            self.assertNotIn(key, result)
            self.assertTrue(value.strip(), key)
            self.assertNotRegex(value, r"[一-龥▁]")
            for token in re.findall(r"GGUF|mmproj|CLIP|VLM|ONNX|GPU|CPU|SHA-256|TFLite|Qwen|ModelScope|Playground|MobileCore|Wi-Fi|Omni|G2D|API|OCR", key):
                self.assertIn(token, value, key)
            result[key] = value
        return result

    def test_catalogs_match_source(self):
        ru, en = self.catalog("ru"), self.catalog("en")
        self.assertEqual(ru.keys(), en.keys())
        for path in (MAIN / "kotlin").rglob("*.kt"):
            keys = set(re.findall(r'uiText\("([^"]+)"\)', path.read_text()))
            self.assertFalse(keys - ru.keys(), (path, keys - ru.keys()))
        self.assertEqual("Язык интерфейса", ru["界面语言"])
        self.assertEqual("Language", en["界面语言"])

    def test_playground_display_fields(self):
        entries = json.loads((MAIN / "assets/mobile-model-playground/catalog-v1.json").read_text())["entries"]
        for code in ("ru", "en"):
            catalog = self.catalog(code)
            for entry in entries:
                for field in ("summary", "validation_label", "origin_label"):
                    self.assertIn(entry[field], catalog)
