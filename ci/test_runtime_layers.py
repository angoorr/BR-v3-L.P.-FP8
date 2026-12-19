import json
from pathlib import Path
import runpy
import tempfile
import unittest

from runtime_layers import ZSTD, runtime_key, verify_cuda, verify_reuse


class RuntimeInputs(unittest.TestCase):
    def test_companion_files_bias_the_third_payload(self):
        split = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/split_runtime.py"))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "venv"
            groups = Path(tmp) / "groups"
            root.mkdir()
            for name, mib in (("largest.so", 20), ("another.so", 18), ("keep.py", 0)):
                with (root / name).open("wb") as file:
                    file.truncate(mib * 1024 * 1024)
            split["partition"](root, groups, companion_bytes=30 * 1024 * 1024)
            self.assertTrue((groups / "0/largest.so").is_file())
            self.assertTrue((root / "another.so").is_file())
            self.assertTrue((root / "keep.py").is_file())
            self.assertEqual(list((groups / "1").iterdir()), [])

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
            {"digest": f"sha256:{char * 64}", "size": size, "mediaType": ZSTD} for char, size in layers
        ]}))
        return path

    def test_release_must_preserve_runtime_prefix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            runtime = [("f", 10), ("a", 100), ("b", 180), ("c", 200), ("d", 250)]
            project = [("e", 5), ("0", 2)]
            base = self.manifest(root / "base.json", runtime)
            candidate = root / "candidate.json"
            stats = verify_reuse(base, self.manifest(candidate, runtime + project))
            self.assertEqual(stats["runtime_compressed_bytes"], 740)
            self.assertEqual(stats["release_overlay_compressed_bytes"], 7)
            self.assertEqual(stats["layers_above_cuda"], 6)
            for changed in [list(reversed(runtime)), [*runtime[:-1], ("e", 250)], [*runtime[:-1], ("d", 251)]]:
                with self.subTest(changed=changed), self.assertRaisesRegex(ValueError, "ordered base layer"):
                    verify_reuse(base, self.manifest(candidate, changed + project))
            with self.assertRaisesRegex(ValueError, "exactly two"):
                verify_reuse(base, self.manifest(candidate, runtime + project + [("e", 190)]))

    def test_cuda_prefix_count_and_zstd(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cuda = root / "cuda-config.json"
            base = root / "runtime-config.json"
            prefix = ["sha256:" + "0" * 64]
            additions = ["sha256:" + c * 64 for c in "1234"]
            manifest = self.manifest(root / "manifest.json", [(c, 100) for c in "01234"])
            cuda.write_text(json.dumps({"rootfs": {"diff_ids": prefix}}))
            base.write_text(json.dumps({"rootfs": {"diff_ids": prefix + additions}}))
            self.assertEqual(verify_cuda(cuda, base, manifest), 1)
            base.write_text(json.dumps({"rootfs": {"diff_ids": additions + prefix}}))
            with self.assertRaisesRegex(ValueError, "uncompressed CUDA"):
                verify_cuda(cuda, base, manifest)
            base.write_text(json.dumps({"rootfs": {"diff_ids": prefix + additions[:-1]}}))
            with self.assertRaisesRegex(ValueError, "four runtime"):
                verify_cuda(cuda, base, manifest)
            base.write_text(json.dumps({"rootfs": {"diff_ids": prefix + additions}}))
            data = json.loads(manifest.read_text())
            data["layers"][0]["mediaType"] = "application/vnd.oci.image.layer.v1.tar+gzip"
            manifest.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, "OCI zstd"):
                verify_cuda(cuda, base, manifest)


if __name__ == "__main__":
    unittest.main()
