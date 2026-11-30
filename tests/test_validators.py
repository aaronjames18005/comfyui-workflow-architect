import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"
sys.path.insert(0, str(ROOT / "validators"))

from graph_validator import markdown_summary, validate_graph
from hardware_fit import (
    BACKEND_PROFILES,
    check_request as check_hardware_fit,
    new_request as new_hardware_fit,
    template as hardware_fit_template,
)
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

    def test_parse_api_preserves_non_link_dict_and_list_widget_values(self):
        raw = {
            "1": {
                "class_type": "WidgetProbe",
                "inputs": {
                    "config": {"prompt": "keep me", "steps": 20},
                    "choices": ["a", "b"],
                    "source": ["1", 0],
                },
            }
        }
        parsed = parse_workflow(raw)
        self.assertEqual(parsed["errors"], [])
        self.assertEqual(len(parsed["links"]), 1)
        node = parsed["nodes"][0]
        self.assertEqual(node["widget_values"]["config"], {"prompt": "keep me", "steps": 20})
        self.assertEqual(node["widget_values"]["choices"], ["a", "b"])
        self.assertIn("config", node["widget_names"])
        self.assertIn("choices", node["widget_names"])
        self.assertEqual(node["input_names"], ["source"])

    def test_parse_api_rejects_malformed_link_reference(self):
        raw = {
            "1": {
                "class_type": "MalformedLinkProbe",
                "inputs": {"bad": ["1"]},
            },
            "2": {
                "class_type": "MalformedLinkProbe",
                "inputs": {"bad": {"source": "1"}},
            },
        }
        parsed = parse_workflow(raw)
        self.assertTrue(
            any("api node 1 input bad has a malformed link reference" in error for error in parsed["errors"])
        )
        self.assertTrue(
            any("api node 2 input bad has a malformed link reference" in error for error in parsed["errors"])
        )
        self.assertEqual(parsed["links"], [])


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


class ComplexWorkflowV21Tests(unittest.TestCase):
    def load_raw(self, name):
        return json.loads((FIXTURES / name).read_text(encoding="utf-8"))

    def validate(self, workflow, **kwargs):
        return validate_graph(str(FIXTURES / workflow), **kwargs)

    def test_parse_complex_valid_reports_all_features(self):
        parsed = parse_workflow(self.load_raw("ui_complex_valid.json"))
        self.assertEqual(parsed["errors"], [])
        self.assertEqual(parsed["support"]["status"], "supported")
        self.assertEqual(parsed["features"]["subgraphs"], 2)
        self.assertEqual(parsed["features"]["nested_subgraphs"], 1)
        self.assertEqual(parsed["features"]["reroutes"], 1)
        self.assertEqual(parsed["features"]["bypassed_nodes"], 1)
        self.assertEqual(parsed["features"]["muted_nodes"], 1)
        self.assertEqual(parsed["features"]["converted_widget_inputs"], 2)
        self.assertEqual(parsed["features"]["primitive_nodes"], 2)
        self.assertEqual(parsed["features"]["virtual_connections"], 4)
        self.assertEqual(parsed["features"]["dynamic_slots"], 1)

    def test_complex_valid_is_v2_with_support_check(self):
        report = self.validate(
            "ui_complex_valid.json",
            object_info_path=str(FIXTURES / "object_info_complex.json"),
        )
        self.assertEqual(report["status"], "V2")
        self.assertEqual(report["errors"], [])
        self.assertTrue(any("dynamic slot" in warning for warning in report["warnings"]))
        support = [check for check in report["checks"] if check["id"] == "complex_graph_support"]
        self.assertEqual(len(support), 1)
        self.assertEqual(support[0]["result"], "pass")
        self.assertTrue(report["counts"]["features"]["nested_subgraphs"] >= 1)

    def test_unsupported_reroute_blocks_validation(self):
        parsed = parse_workflow(self.load_raw("ui_complex_unsupported.json"))
        self.assertEqual(parsed["support"]["status"], "unsupported")
        self.assertTrue(any("multiple connections" in error for error in parsed["errors"]))
        report = self.validate("ui_complex_unsupported.json")
        self.assertEqual(report["status"], "V0")
        self.assertTrue(
            any(
                check["id"] in ("parse", "complex_graph_support") and check["result"] == "fail"
                for check in report["checks"]
            )
        )

    def test_complex_valid_reports_skipped_nodes(self):
        report = self.validate(
            "ui_complex_valid.json",
            object_info_path=str(FIXTURES / "object_info_complex.json"),
        )
        skipped = {entry["id"]: entry for entry in report["skipped_nodes"]}
        self.assertIn("3", skipped)
        self.assertIn("4", skipped)
        self.assertIn("10", skipped)
        self.assertEqual(skipped["3"]["complex_role"], "primitive")
        self.assertIn("ui_generated", skipped["3"]["reasons"])
        self.assertIn("input_types", skipped["4"]["checks_skipped"])
        self.assertIn("links", skipped["4"]["checks_reduced"])
        self.assertNotIn("input_types", skipped["10"]["checks_skipped"])
        check = [item for item in report["checks"] if item["id"] == "skipped_nodes"]
        self.assertEqual(check[0]["result"], "warn")
        markdown = markdown_summary(report)
        self.assertIn("Skipped nodes:", markdown)
        self.assertIn("| 10 | CheckpointLoaderSimple | bypassed |", markdown)

    def test_architecture_valid_matches_required_components(self):
        report = self.validate(
            "api_model_architecture_valid.json",
            object_info_path=str(FIXTURES / "object_info_complex.json"),
        )
        self.assertEqual(report["status"], "V2")
        self.assertEqual(report["errors"], [])
        known = {item["architecture"] for item in report["compatibility"]["known"]}
        self.assertEqual(known, {"z_image", "lumina2", "ae"})
        self.assertEqual(report["compatibility"]["unknown"], [])
        self.assertEqual(report["compatibility"]["incompatible"], [])

    def test_architecture_incompatible_is_reported(self):
        report = self.validate(
            "api_model_architecture_invalid.json",
            object_info_path=str(FIXTURES / "object_info_complex.json"),
        )
        self.assertEqual(report["status"], "V0")
        self.assertTrue(
            any("known incompatible setting" in error for error in report["errors"])
        )
        self.assertTrue(report["compatibility"]["incompatible"])
        self.assertTrue(report["compatibility"]["unknown"])

    def test_real_user_workflow_parses_without_loss(self):
        path = ROOT / "data" / "2026-11-30" / "workflows" / "z_image_turbo_int8_user_run.json"
        parsed = parse_workflow(json.loads(path.read_text(encoding="utf-8")))
        self.assertEqual(parsed["errors"], [])
        self.assertEqual(parsed["support"]["status"], "supported")
        self.assertEqual(len(parsed["nodes"]), 20)
        self.assertEqual(len(parsed["links"]), 19)
        self.assertEqual(parsed["features"]["subgraphs"], 1)
        self.assertEqual(parsed["features"]["converted_widget_inputs"], 8)
        self.assertEqual(parsed["features"]["virtual_connections"], 9)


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


class HardwareFitTests(unittest.TestCase):
    def test_template_defaults(self):
        data = hardware_fit_template()
        self.assertEqual(data["hardware"]["vram_gb"], None)
        self.assertEqual(data["hardware"]["backend_profile"], "auto")
        self.assertEqual(data["hardware"]["evidence"], "E0")
        self.assertEqual(data["workload"]["task"], "text-to-image")
        self.assertEqual(data["candidates"], [])
        self.assertEqual(
            BACKEND_PROFILES,
            {"auto", "cuda", "mps", "rocm", "cpu", "other", "unknown"},
        )

    def test_new_request_must_be_filled(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "hardware-fit.json"
            new_hardware_fit(str(path))
            report = check_hardware_fit(str(path))
            self.assertEqual(report["status"], "invalid")
            self.assertIn("hardware.vram_gb must be a positive number", report["errors"])
            self.assertIn("candidates must be a non-empty array", report["errors"])

    def test_valid_fixture_ranks_by_fit(self):
        report = check_hardware_fit(str(FIXTURES / "hardware_fit_valid.json"))
        self.assertEqual(report["status"], "checked")
        self.assertEqual(report["fit_tier"], "F2")
        self.assertEqual(report["errors"], [])
        assessment = report["assessment"]
        self.assertEqual(assessment["ranking"], ["z-image-int8", "large-unknown"])
        self.assertEqual(assessment["workload_pressure"]["level"], "standard")
        self.assertEqual(assessment["candidates"][0]["verdict"], "tight")
        self.assertEqual(assessment["candidates"][0]["fit_tier"], "F2")
        self.assertEqual(assessment["candidates"][1]["verdict"], "over-budget")
        self.assertEqual(assessment["candidates"][1]["fit_tier"], "F1")
        self.assertIn("planning band only", " ".join(assessment["candidates"][1]["notes"]))
        self.assertTrue(any("not confirmed installed" in warning for warning in report["warnings"]))

    def test_mps_fixture_uses_unified_memory_planning_band(self):
        report = check_hardware_fit(str(FIXTURES / "hardware_fit_mps_valid.json"))
        self.assertEqual(report["status"], "checked")
        self.assertEqual(report["errors"], [])
        self.assertEqual(report["fit_tier"], "F1")
        backend = report["assessment"]["backend"]
        self.assertEqual(backend["profile"], "mps")
        self.assertEqual(backend["profile_source"], "inferred")
        self.assertIn("memory_model", backend)
        notes = " ".join(backend["notes"])
        self.assertIn("unified memory", notes)
        self.assertIn("planning band only", notes)
        candidate = report["assessment"]["candidates"][0]
        self.assertEqual(candidate["vram_low_gb"], 7)
        self.assertEqual(candidate["vram_high_gb"], 12)
        self.assertEqual(candidate["verdict"], "over-budget")
        self.assertTrue(
            any("peak unified-memory" in fact for fact in report["assessment"]["next_user_facts"])
        )
        self.assertIn("Backend profile: mps", report["rendered"])

    def test_explicit_backend_profile_overrides_inference(self):
        data = json.loads((FIXTURES / "hardware_fit_mps_valid.json").read_text(encoding="utf-8"))
        data["hardware"]["backend_profile"] = "cuda"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "hardware-fit.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            report = check_hardware_fit(str(path))
        self.assertEqual(report["status"], "checked")
        backend = report["assessment"]["backend"]
        self.assertEqual(backend["profile"], "cuda")
        self.assertEqual(backend["profile_source"], "request")
        candidate = report["assessment"]["candidates"][0]
        self.assertEqual(candidate["vram_low_gb"], 6)
        self.assertEqual(candidate["vram_high_gb"], 10)

    def test_invalid_backend_profile_blocks_assessment(self):
        data = json.loads((FIXTURES / "hardware_fit_mps_valid.json").read_text(encoding="utf-8"))
        data["hardware"]["backend_profile"] = "vulkan"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "hardware-fit.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            report = check_hardware_fit(str(path))
        self.assertEqual(report["status"], "invalid")
        self.assertIn("hardware.backend_profile", " ".join(report["errors"]))

    def test_mps_vram_above_system_ram_warns(self):
        data = json.loads((FIXTURES / "hardware_fit_mps_valid.json").read_text(encoding="utf-8"))
        data["hardware"]["system_ram_gb"] = 6
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "hardware-fit.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            report = check_hardware_fit(str(path))
        self.assertEqual(report["status"], "checked")
        self.assertTrue(any("system_ram_gb" in warning for warning in report["warnings"]))

    def test_invalid_fixture_blocks_assessment(self):
        report = check_hardware_fit(str(FIXTURES / "hardware_fit_invalid.json"))
        self.assertEqual(report["status"], "invalid")
        self.assertIsNone(report["assessment"])
        errors = "\n".join(report["errors"])
        self.assertIn("hardware.vram_gb", errors)
        self.assertIn("hardware.evidence", errors)
        self.assertIn("workload.task", errors)
        self.assertIn("candidate .size_class is not supported", errors)


if __name__ == "__main__":
    unittest.main()
