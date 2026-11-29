import argparse
import json
from pathlib import Path
from typing import Any, Dict, List

REQUIRED_FIELDS = [
    "schema_version",
    "workflow_id",
    "workflow_name",
    "task",
    "format",
    "source_files",
    "model",
    "dependencies",
    "nodes",
    "connections",
    "settings",
    "compatibility",
    "evidence",
    "validation",
    "execution",
    "promotion",
]
EVIDENCE_TIERS = {"E0", "E1", "E2", "E3", "E4"}
VALIDATION_TIERS = {"V0", "V1", "V2", "V3"}
EXECUTION_TIERS = {"X0", "X1", "X2"}
PROMOTION_STATUSES = {"documented-variant", "default"}


def template() -> Dict[str, Any]:
    return {
        "schema_version": "1.0",
        "workflow_id": "wf-new",
        "workflow_name": "Untitled workflow",
        "task": "text-to-image",
        "format": "unspecified",
        "source_files": [],
        "model": {
            "architecture": None,
            "family": None,
            "exact_filename": None,
            "format": None,
            "loader": None,
            "text_encoder": None,
            "vae": None,
            "dependencies": [],
            "min_comfyui_version": None,
            "hardware": None,
            "licence": None,
            "evidence_date": None,
            "evidence": "E0",
        },
        "dependencies": [],
        "nodes": [],
        "connections": [],
        "settings": {},
        "compatibility": {
            "comfyui_version": None,
            "custom_nodes": [],
            "notes": [],
        },
        "evidence": {
            "tier": "E0",
            "sources": [],
            "user_run_report": None,
        },
        "validation": {
            "tier": "V0",
            "object_info_source": None,
            "server_response": None,
            "checks": [],
            "date": None,
        },
        "execution": {
            "tier": "X0",
            "run_report": None,
            "output_path": None,
            "quality_confirmed_by": None,
            "date": None,
        },
        "promotion": {"status": "documented-variant"},
    }


def new_manifest(path: str) -> None:
    Path(path).write_text(json.dumps(template(), indent=2) + "\n", encoding="utf-8")


def check_manifest(path: str) -> Dict[str, Any]:
    report: Dict[str, Any] = {
        "file": path,
        "status": "invalid",
        "errors": [],
        "warnings": [],
    }
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception as error:
        report["errors"].append(f"cannot read manifest: {error}")
        return report
    if not isinstance(data, dict):
        report["errors"].append("manifest root is not an object")
        return report
    for field in REQUIRED_FIELDS:
        if field not in data:
            report["errors"].append(f"missing field {field}")
    if report["errors"]:
        return report

    if data.get("schema_version") != "1.0":
        report["errors"].append("schema_version must be 1.0")
    if data.get("format") not in ("ui", "api", "unspecified"):
        report["errors"].append("format must be ui, api or unspecified")
    for field in ("workflow_id", "workflow_name", "task"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            report["errors"].append(f"{field} must be a non-empty string")
    for field in ("source_files", "dependencies", "nodes", "connections"):
        if not isinstance(data.get(field), list):
            report["errors"].append(f"{field} must be an array")

    model = data.get("model")
    if not isinstance(model, dict):
        report["errors"].append("model must be an object")
        model = {}
    if model.get("exact_filename") and model.get("format") in (None, "unknown"):
        report["warnings"].append("model has an exact filename but no declared file format")
    if model.get("loader") and model.get("evidence") not in EVIDENCE_TIERS:
        report["errors"].append("model.evidence must be an E-tier")
    for dependency in data.get("dependencies", []):
        if not isinstance(dependency, dict):
            report["errors"].append("each dependency must be an object")
            continue
        for field in ("name", "type", "version"):
            if field not in dependency:
                report["errors"].append(f"dependency missing {field}")
        if dependency.get("type") == "external-api" and not dependency.get("evidence"):
            report["warnings"].append(
                f"external dependency {dependency.get('name')} has no evidence source"
            )

    evidence = data.get("evidence")
    if not isinstance(evidence, dict):
        report["errors"].append("evidence must be an object")
        evidence = {}
    evidence_tier = evidence.get("tier")
    if evidence_tier not in EVIDENCE_TIERS:
        report["errors"].append("evidence.tier must be E0-E4")
    if evidence_tier == "E3" and not evidence.get("sources"):
        report["warnings"].append("E3 evidence has no inventory source")
    if evidence_tier == "E4" and not isinstance(evidence.get("user_run_report"), dict):
        report["errors"].append("E4 evidence requires evidence.user_run_report")

    validation = data.get("validation")
    if not isinstance(validation, dict):
        report["errors"].append("validation must be an object")
        validation = {}
    validation_tier = validation.get("tier")
    if validation_tier not in VALIDATION_TIERS:
        report["errors"].append("validation.tier must be V0-V3")
    if validation_tier in ("V2", "V3") and not validation.get("object_info_source"):
        report["errors"].append(f"{validation_tier} requires validation.object_info_source")
    if validation_tier == "V3" and not validation.get("server_response"):
        report["errors"].append("V3 requires validation.server_response")

    execution = data.get("execution")
    if not isinstance(execution, dict):
        report["errors"].append("execution must be an object")
        execution = {}
    execution_tier = execution.get("tier")
    if execution_tier not in EXECUTION_TIERS:
        report["errors"].append("execution.tier must be X0-X2")
    if execution_tier in ("X1", "X2") and not isinstance(execution.get("run_report"), dict):
        report["errors"].append(f"{execution_tier} requires execution.run_report")
    if execution_tier in ("X1", "X2") and evidence_tier != "E4":
        report["errors"].append(f"{execution_tier} requires evidence.tier E4")
    if execution_tier == "X2":
        if not execution.get("output_path"):
            report["errors"].append("X2 requires execution.output_path")
        if execution.get("quality_confirmed_by") != "user":
            report["errors"].append("X2 requires execution.quality_confirmed_by to be user")

    promotion = data.get("promotion")
    if not isinstance(promotion, dict):
        report["errors"].append("promotion must be an object")
        promotion = {}
    if promotion.get("status") not in PROMOTION_STATUSES:
        report["errors"].append("promotion.status must be documented-variant or default")
    if promotion.get("status") == "default":
        if evidence_tier != "E4":
            report["errors"].append("default promotion requires evidence.tier E4")
        if execution_tier != "X2":
            report["errors"].append("default promotion requires execution.tier X2")
        if validation_tier not in ("V2", "V3"):
            report["errors"].append("default promotion requires validation.tier V2 or V3")

    report["status"] = "valid" if not report["errors"] else "invalid"
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Create and check structured workflow specifications")
    sub = parser.add_subparsers(dest="command", required=True)
    new_parser = sub.add_parser("new")
    new_parser.add_argument("--out", required=True)
    check_parser = sub.add_parser("check")
    check_parser.add_argument("--file", required=True)
    check_parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.command == "new":
        new_manifest(args.out)
        print(f"created {args.out}")
        return
    report = check_manifest(args.file)
    rendered = json.dumps(report, indent=2, sort_keys=True) if args.json else (
        f"Manifest status: {report['status']}\n"
        f"Errors: {len(report['errors'])}\n"
        f"Warnings: {len(report['warnings'])}\n"
        + "\n".join(report["errors"] + report["warnings"])
    )
    print(rendered)
    if report["errors"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
