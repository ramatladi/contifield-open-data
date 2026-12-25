import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest

MODULE = Path(__file__).resolve().parents[1] / "scripts" / "build-world-data.py"
spec = importlib.util.spec_from_file_location("world_builder", MODULE)
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)

class WorldDataControls(unittest.TestCase):
    def test_source_lock_validates_schema_and_identifier(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "lock.json"
            good = {"schemaVersion": 1, "datasetId": "test-edition"}
            path.write_text(json.dumps(good))
            self.assertEqual(builder.read_lock(path), good)
            for bad in ({"schemaVersion": 2, "datasetId": "test-edition"},
                        {"schemaVersion": 1, "datasetId": "../escape"}):
                with self.subTest(bad=bad):
                    path.write_text(json.dumps(bad))
                    with self.assertRaises(ValueError):
                        builder.read_lock(path)

    def test_written_bytes_match_receipt(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "generated" / "test.json"
            receipt = builder.write_json(path, {"name": "fixture", "value": 1})
            raw = path.read_bytes()
            self.assertEqual(receipt["bytes"], len(raw))
            self.assertEqual(receipt["sha256"], hashlib.sha256(raw).hexdigest())
            self.assertEqual(builder.digest(path), receipt["sha256"])
            path.write_bytes(raw + b"x")
            self.assertNotEqual(builder.digest(path), receipt["sha256"])

    def test_source_archive_rejects_traversal(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            archive = root / "unsafe.tar.gz"
            with tarfile.open(archive, "w:gz") as tar:
                info = tarfile.TarInfo("../escape")
                info.size = 1
                tar.addfile(info, io.BytesIO(b"x"))
            with self.assertRaises(ValueError):
                builder.extract_sources([archive], root / "out")
            self.assertFalse((root / "escape").exists())
