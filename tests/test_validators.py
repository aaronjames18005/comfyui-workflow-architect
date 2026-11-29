import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"
sys.path.insert(0, str(ROOT / "validators"))

from graph_validator import validate_graph
from manifest import check_manifest, new_manifest, template
from object_info import load_object_info, node_spec, widget_order
from workflow_format import detect_format, parse_workflow


class WorkflowFormatTests(unittest.TestCase):
    def load_raw(self, name):
        return json.loads((FIXTURES / name).read_text(encoding="utf-8"))

    def test_detect_formats(self):
        self.assertEqual(detect_format(self.load_raw("ui_valid.json")), "ui")
        self.assertEqual(detect_format(self.load_raw("api_valid.json")), "api")

    def test_parse_ui(self):
        parsed = parse_workflow(self.load_raw("ui_valid.json"))
        self.assertEqual(parsed["format"], "ui")
        self.assertEqual(len(parsed["nodes"]), 7)
        self.assertEqual(len(parsed["links"]), 9)
        links = {
            (link["source"], link["source_slot"], link["target"], link["target_slot"])
            for link in parsed["links"]
        }
        self.assertIn(("1", 0, "5", 0), links)
        self.assertIn(("6", 0, "7", 0), links)

    def test_parse_api(self):
        parsed = parse_workflow(self.load_raw("api_valid.json"))
        self.assertEqual(parsed["format"], "api")
        self.assertEqual(len(parsed["nodes"]), 7)
        self.assertEqual(parsed["links"][0]["source"], "1")
        self.assertEqual(parsed["links"][0]["target_input"], "clip")


class ObjectInfoTests(unittest.TestCase):
    def test_widget_order_excludes_link_inputs(self):
        schema = load_object_info(str(FIXTURES / "object_info.json"))
        spec = node_spec(schema, "KSampler")
        self.assertEqual(
            widget_order(spec),
            ["seed", "steps", "cfg", "sampler_name", "scheduler", "denoise"],
        )

    def test_missing_node_returns_none(self):
        schema = load_object_info(str(FIXTURES / "object_info.json"))
        self.assertIsNone(node_spec(schema, "NotANode"))


class GraphValidatorTests(unittest.TestCase):
    def validate(self, workflow, **kwargs):
        return validate_graph(str(FIXTURES / workflow), **kwargs)

    def test_valid_ui_is_v2(self):
        report = self.validate(
            "ui_valid.json", object_info_path=str(FIXTURES / "object_info.json")
        )
        self.assertEqual(report["status"], "V2")
        self.assertEqual(report["errors"], [])

    def test_valid_api_is_v2(self):
        report = self.validate(
            "api_valid.json", object_info_path=str(FIXTURES / "object_info.json")
        )
        self.assertEqual(report["status"], "V2")
        self.assertEqual(report["errors"], [])

    def test_server_response_promotes_to_v3(self):
        report = self.validate(
            "api_valid.json",
            object_info_path=str(FIXTURES / "object_info.json"),
            server_response_path=str(FIXTURES / "server_response_ok.json"),
        )
        self.assertEqual(report["status"], "V3")
        self.assertEqual(report["errors"], [])

    def test_no_object_info_is_v1(self):
        report = self.validate("api_valid.json")
        self.assertEqual(report["status"], "V1")
        self.assertTrue(
            any(
                check["id"] == "object_info_source" and "object_info" in check["detail"].lower()
                for check in report["checks"]
            )
        )

    def test_invalid_graph_reports_all_core_failures(self):
        report = self.validate(
            "api_invalid.json", object_info_path=str(FIXTURES / "object_info.json")
        )
        self.assertEqual(report["status"], "V0")
        errors = "\n".join(report["errors"])
        self.assertIn("type mismatch", errors)
        self.assertIn("missing: 5 KSampler.denoise", errors)
        self.assertIn("source node 99 does not exist", errors)
        self.assertIn("expected INT, got str", errors)
        self.assertIn("unsupported model extension", errors)


class ManifestTests(unittest.TestCase):
    def test_template_defaults(self):
        data = template()
        self.assertEqual(data["evidence"]["tier"], "E0")
        self.assertEqual(data["validation"]["tier"], "V0")
        self.assertEqual(data["execution"]["tier"], "X0")
        self.assertEqual(data["promotion"]["status"], "documented-variant")

    def test_new_manifest_is_valid(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manifest.json"
            new_manifest(str(path))
            report = check_manifest(str(path))
            self.assertEqual(report["status"], "valid")
            self.assertEqual(report["errors"], [])

    def test_valid_fixture(self):
        report = check_manifest(str(FIXTURES / "manifest_valid.json"))
        self.assertEqual(report["status"], "valid")
        self.assertEqual(report["errors"], [])

    def test_invalid_fixture_blocks_promotion(self):
        report = check_manifest(str(FIXTURES / "manifest_invalid.json"))
        self.assertEqual(report["status"], "invalid")
        errors = "\n".join(report["errors"])
        self.assertIn("E4 evidence requires evidence.user_run_report", errors)
        self.assertIn("V3 requires validation.object_info_source", errors)
        self.assertIn("V3 requires validation.server_response", errors)
        self.assertIn("default promotion requires execution.tier X2", errors)


if __name__ == "__main__":
    unittest.main()
