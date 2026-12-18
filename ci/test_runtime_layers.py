import json
from pathlib import Path
import tempfile
import unittest

from runtime_layers import runtime_key, verify_reuse


class RuntimeInputs(unittest.TestCase):
    def test_project_only_edits_keep_the_runtime_key(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "custom_nodes").mkdir()
            (root / "scripts").mkdir()
            runtime_input = root / "scripts/install.py"
            runtime_input.write_text("base")
            (root / ".dockerignore").write_text("__pycache__")
            (root / "custom_nodes/node.py").write_text("extension")
            dockerfile = root / "Dockerfile"
            recipe = b"FROM alpine AS runtime-base\nRUN --mount=type=bind,source=scripts/install.py,target=/tmp/install.py true"
            boundary = b"\nFROM scratch AS project-files\n"
            dockerfile.write_bytes(recipe + boundary + b"COPY workflows/ /workflows/")
            initial = runtime_key(root)
            dockerfile.write_bytes(recipe + boundary + b"COPY project/ /project/")
            self.assertEqual(initial, runtime_key(root))
            runtime_input.write_text("updated base")
            self.assertNotEqual(initial, runtime_key(root))


class LayerReuse(unittest.TestCase):
    @staticmethod
    def manifest(path, layers):
        path.write_text(json.dumps({"schemaVersion": 2, "layers": [
            {"digest": f"sha256:{char * 64}", "size": size} for char, size in layers
        ]}))
        return path

    def test_release_must_preserve_runtime_prefix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            runtime = [("a", 100), ("b", 180)]
            project = [("c", 5), ("d", 2)]
            base = self.manifest(root / "base.json", runtime)
            candidate = root / "candidate.json"
            stats = verify_reuse(base, self.manifest(candidate, runtime + project))
            self.assertEqual(stats["runtime_compressed_bytes"], 280)
            self.assertEqual(stats["release_overlay_compressed_bytes"], 7)
            for changed in [list(reversed(runtime)), [("a", 100), ("e", 180)], [("a", 100), ("b", 181)]]:
                with self.subTest(changed=changed), self.assertRaisesRegex(ValueError, "ordered base layer"):
                    verify_reuse(base, self.manifest(candidate, changed + project))
            with self.assertRaisesRegex(ValueError, "exactly two"):
                verify_reuse(base, self.manifest(candidate, runtime + project + [("e", 190)]))


if __name__ == "__main__":
    unittest.main()
