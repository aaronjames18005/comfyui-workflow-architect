import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
from workflow_format import load_workflow
from object_info import load_object_info, node_spec, widget_order

KNOWN_TYPES = {
    "MODEL",
    "CLIP",
    "VAE",
    "LATENT",
    "IMAGE",
    "MASK",
    "CONDITIONING",
    "INT",
    "FLOAT",
    "STRING",
    "BOOLEAN",
}
NUMERIC_TYPES = {"INT", "FLOAT"}
STRUCTURAL_CHECKS = {"format", "parse", "links", "required_inputs", "graph_integrity"}
SCHEMA_CHECKS = {"node_existence", "input_types", "type_compatibility", "widget_values", "model_compatibility"}


def add_check(report: Dict[str, Any], check_id: str, name: str, result: str, detail: str) -> None:
    report["checks"].append({"id": check_id, "name": name, "result": result, "detail": detail})
    if result == "fail":
        report["errors"].append(f"{name}: {detail}")
    elif result == "warn":
        report["warnings"].append(f"{name}: {detail}")


def build_index(graph: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    return {node["id"]: node for node in graph["nodes"]}


def input_spec_for_name(spec: Dict[str, Any], name: str) -> Optional[Dict[str, Any]]:
    if name in spec["required"]:
        return spec["required"][name]
    if name in spec["optional"]:
        return spec["optional"][name]
    return None


def provided_input_names(node: Dict[str, Any], spec: Optional[Dict[str, Any]]) -> List[str]:
    names = list(node.get("input_names") or [])
    if node.get("ui") is not None and spec is not None:
        order = widget_order(spec)
        values = node.get("widget_values") or []
        for name in order[: len(values)]:
            if name not in names:
                names.append(name)
    return names


def widget_value_map(node: Dict[str, Any], spec: Dict[str, Any]) -> Dict[str, Any]:
    values = node.get("widget_values")
    if isinstance(values, dict):
        return dict(values)
    if isinstance(values, list):
        order = widget_order(spec)
        return {name: values[index] for index, name in enumerate(order[: len(values)])}
    return {}


def value_problem(value: Any, spec: Dict[str, Any]) -> Optional[str]:
    kind = spec.get("type")
    options = spec.get("options")
    if kind == "COMBO":
        if options and value not in options:
            return f"value {value!r} is not in allowed options {options}"
        return None
    if kind == "INT":
        if isinstance(value, bool) or not isinstance(value, int):
            return f"expected INT, got {type(value).__name__}"
        return None
    if kind == "FLOAT":
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return f"expected FLOAT, got {type(value).__name__}"
        return None
    if kind == "STRING":
        if not isinstance(value, str):
            return f"expected STRING, got {type(value).__name__}"
        return None
    if kind == "BOOLEAN":
        if not isinstance(value, bool):
            return f"expected BOOLEAN, got {type(value).__name__}"
        return None
    return None


def type_result(source_type: str, target_type: str) -> Tuple[bool, bool]:
    if source_type == "*" or target_type == "*":
        return True, True
    if source_type == target_type:
        return True, True
    if source_type in NUMERIC_TYPES and target_type in NUMERIC_TYPES:
        return True, True
    if source_type in KNOWN_TYPES and target_type in KNOWN_TYPES:
        return False, True
    return False, False


def load_json_file(path: str) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def default_model_compat_path() -> Path:
    return Path(__file__).resolve().parents[1] / "knowledge" / "model_compatibility.json"


def validate_graph(
    workflow_path: str,
    object_info_path: Optional[str] = None,
    server_response_path: Optional[str] = None,
    model_compat_path: Optional[str] = None,
) -> Dict[str, Any]:
    graph = load_workflow(workflow_path)
    report: Dict[str, Any] = {
        "tool_version": "0.1.0",
        "status": "V0",
        "workflow": {"source": workflow_path, "format": graph["format"]},
        "sources": {
            "object_info": object_info_path,
            "server_response": server_response_path,
            "model_compatibility": model_compat_path or str(default_model_compat_path()),
        },
        "counts": {
            "nodes": len(graph["nodes"]),
            "links": len(graph["links"]),
        },
        "checks": [],
        "errors": [],
        "warnings": [],
    }

    add_check(
        report,
        "format",
        "Format detection",
        "pass" if graph["format"] in ("ui", "api") else "fail",
        f"detected {graph['format']} workflow format",
    )
    add_check(
        report,
        "parse",
        "JSON parse integrity",
        "pass" if not graph["errors"] else "fail",
        "no parser errors" if not graph["errors"] else "; ".join(graph["errors"]),
    )
    if graph["format"] not in ("ui", "api") or graph["errors"]:
        return report

    schema = None
    if object_info_path:
        try:
            schema = load_object_info(path=object_info_path)
            add_check(
                report,
                "object_info_source",
                "Local node definitions",
                "pass",
                f"loaded {schema['count']} node definitions from {object_info_path}",
            )
        except Exception as error:
            add_check(report, "object_info_source", "Local node definitions", "fail", str(error))
            return report
    else:
        add_check(
            report,
            "object_info_source",
            "Local node definitions",
            "skip",
            "no object_info supplied; node names, input names and types are not checked",
        )

    nodes_by_id = build_index(graph)

    link_errors: List[str] = []
    seen_link_ids: set = set()
    for link in graph["links"]:
        link_id = str(link.get("id"))
        if link_id in seen_link_ids:
            link_errors.append(f"duplicate link id {link_id}")
        seen_link_ids.add(link_id)
        source = nodes_by_id.get(str(link.get("source")))
        target = nodes_by_id.get(str(link.get("target")))
        if source is None:
            link_errors.append(f"link {link_id} source node {link.get('source')} does not exist")
        if target is None:
            link_errors.append(f"link {link_id} target node {link.get('target')} does not exist")
        if source is None or target is None:
            continue
        target_input = link.get("target_input")
        if target_input is None:
            slot = link.get("target_slot")
            names = target.get("input_names") or []
            if isinstance(slot, int) and 0 <= slot < len(names):
                target_input = names[slot]
                link["target_input"] = target_input
            else:
                link_errors.append(
                    f"link {link_id} target slot {slot} cannot be resolved to an input name"
                )
        if target_input is not None:
            target_spec = node_spec(schema, target["type"]) if schema else None
            if target_spec is not None:
                if input_spec_for_name(target_spec, target_input) is None:
                    link_errors.append(
                        f"link {link_id} targets {target['type']}.{target_input}, which is not in local node definitions"
                    )
            elif target_input not in (target.get("input_names") or []):
                link_errors.append(
                    f"link {link_id} targets {target['type']}.{target_input}, which is not listed in the workflow"
                )
        source_slot = link.get("source_slot")
        source_spec = node_spec(schema, source["type"]) if schema else None
        if source_spec is not None:
            output_count = len(source_spec["output"])
            if not isinstance(source_slot, int) or source_slot < 0 or source_slot >= output_count:
                link_errors.append(
                    f"link {link_id} source slot {source_slot} is out of range for {source['type']}"
                )
        elif source.get("ui") is not None:
            output_names = source.get("output_names") or []
            if isinstance(source_slot, int) and not (0 <= source_slot < len(output_names)):
                link_errors.append(
                    f"link {link_id} source slot {source_slot} is out of range for {source['type']}"
                )
    add_check(
        report,
        "links",
        "Link integrity",
        "pass" if not link_errors else "fail",
        "all link endpoints and slots resolve" if not link_errors else "; ".join(link_errors),
    )

    missing_required: List[str] = []
    unknown_nodes: List[str] = []
    for node in graph["nodes"]:
        spec = node_spec(schema, node["type"]) if schema else None
        if schema is not None and spec is None:
            unknown_nodes.append(f"{node['id']} ({node['type']})")
            continue
        if spec is None:
            continue
        provided = set(provided_input_names(node, spec))
        for name in spec["required"]:
            if name not in provided:
                missing_required.append(f"{node['id']} {node['type']}.{name}")
    if schema is None:
        add_check(report, "required_inputs", "Required inputs", "skip", "no local node definitions")
        add_check(report, "node_existence", "Node existence", "skip", "no local node definitions")
    else:
        add_check(
            report,
            "node_existence",
            "Node existence",
            "pass" if not unknown_nodes else "fail",
            "all node types found" if not unknown_nodes else "unknown: " + ", ".join(unknown_nodes),
        )
        add_check(
            report,
            "required_inputs",
            "Required inputs",
            "pass" if not missing_required else "fail",
            "all required inputs present" if not missing_required else "missing: " + ", ".join(missing_required),
        )

    type_errors: List[str] = []
    type_unknown: List[str] = []
    for link in graph["links"]:
        source = nodes_by_id.get(str(link.get("source")))
        target = nodes_by_id.get(str(link.get("target")))
        if source is None or target is None:
            continue
        source_type = None
        source_spec = node_spec(schema, source["type"]) if schema else None
        source_slot = link.get("source_slot")
        if source_spec is not None and isinstance(source_slot, int) and source_slot < len(source_spec["output"]):
            source_type = source_spec["output"][source_slot]
        elif link.get("type"):
            source_type = str(link["type"])
        target_spec = node_spec(schema, target["type"]) if schema else None
        target_input = link.get("target_input")
        target_item = input_spec_for_name(target_spec, target_input) if target_spec and target_input else None
        target_type = target_item.get("type") if target_item else None
        if not source_type or not target_type:
            type_unknown.append(f"link {link.get('id')}")
            continue
        ok, known = type_result(source_type, target_type)
        if known and not ok:
            type_errors.append(
                f"type mismatch: link {link.get('id')} connects {source_type} to {target_type} at {target['type']}.{target_input}"
            )
        elif not known:
            type_unknown.append(f"link {link.get('id')}")
    if schema is None:
        add_check(report, "input_types", "Input type names", "skip", "no local node definitions")
        add_check(report, "type_compatibility", "Type compatibility", "skip", "no local node definitions")
    else:
        add_check(
            report,
            "input_types",
            "Input type names",
            "pass" if not type_unknown else "warn",
            "all linked input names resolved" if not type_unknown else "unresolved for " + ", ".join(type_unknown),
        )
        add_check(
            report,
            "type_compatibility",
            "Type compatibility",
            "pass" if not type_errors else "fail",
            "all known linked types match" if not type_errors else "; ".join(type_errors),
        )

    widget_errors: List[str] = []
    widget_warnings: List[str] = []
    if schema is None:
        add_check(report, "widget_values", "Widget values", "skip", "no local node definitions")
    else:
        for node in graph["nodes"]:
            spec = node_spec(schema, node["type"])
            if spec is None:
                continue
            strict = node.get("ui") is None
            for name, value in widget_value_map(node, spec).items():
                item = input_spec_for_name(spec, name)
                if item is None:
                    continue
                problem = value_problem(value, item)
                if problem is None:
                    continue
                message = f"{node['id']} {node['type']}.{name}: {problem}"
                if strict:
                    widget_errors.append(message)
                else:
                    widget_warnings.append(message)
        result = "fail" if widget_errors else "warn" if widget_warnings else "pass"
        detail = (
            "; ".join(widget_errors)
            if widget_errors
            else "; ".join(widget_warnings)
            if widget_warnings
            else "widget values match declared input types"
        )
        add_check(report, "widget_values", "Widget values", result, detail)

    compat_path = model_compat_path or str(default_model_compat_path())
    if Path(compat_path).exists():
        try:
            rules_payload = load_json_file(compat_path)
            rules = rules_payload.get("rules", []) if isinstance(rules_payload, dict) else []
            compat_errors: List[str] = []
            compat_warnings: List[str] = []
            matched = 0
            for rule in rules:
                loader = rule.get("loader")
                for node in graph["nodes"]:
                    if node["type"] != loader:
                        continue
                    matched += 1
                    provided = set(provided_input_names(node, node_spec(schema, node["type"]) if schema else None))
                    for name in rule.get("required_inputs", []):
                        if name not in provided:
                            compat_errors.append(f"{node['id']} {loader}.{name} is missing")
                    filenames: List[str] = []
                    values = node.get("widget_values")
                    if isinstance(values, dict):
                        candidates = list(values.values())
                    elif isinstance(values, list):
                        candidates = values
                    else:
                        candidates = []
                    for value in candidates:
                        if isinstance(value, str) and "." in value:
                            filenames.append(value)
                    allowed = [str(item).lower() for item in rule.get("file_extensions", [])]
                    if not filenames:
                        compat_warnings.append(f"{node['id']} {loader} has no exact model filename")
                        continue
                    for filename in filenames:
                        suffix = Path(filename).suffix.lower()
                        if allowed and suffix not in allowed:
                            compat_errors.append(
                                f"{node['id']} unsupported model extension {suffix} for {loader}: {filename}"
                            )
            result = "fail" if compat_errors else "warn" if compat_warnings else "pass" if matched else "skip"
            detail = (
                "; ".join(compat_errors)
                if compat_errors
                else "; ".join(compat_warnings)
                if compat_warnings
                else "model loader file inputs match compatibility rules"
                if matched
                else "no loader rules matched this workflow"
            )
            add_check(report, "model_compatibility", "Model loader compatibility", result, detail)
        except Exception as error:
            add_check(report, "model_compatibility", "Model loader compatibility", "warn", str(error))
    else:
        add_check(report, "model_compatibility", "Model loader compatibility", "skip", "no compatibility rules file")

    sinks: List[str] = []
    for node in graph["nodes"]:
        spec = node_spec(schema, node["type"]) if schema else None
        if spec is not None and spec["output_node"]:
            sinks.append(node["id"])
            continue
        lowered = node["type"].lower()
        if any(token in lowered for token in ("save", "preview", "output")):
            sinks.append(node["id"])
    reverse: Dict[str, List[str]] = {}
    for link in graph["links"]:
        source = str(link.get("source"))
        target = str(link.get("target"))
        reverse.setdefault(target, []).append(source)
    reachable = set()
    stack = list(sinks)
    while stack:
        current = stack.pop()
        if current in reachable:
            continue
        reachable.add(current)
        stack.extend(reverse.get(current, []))
    unreachable = [node["id"] for node in graph["nodes"] if node["id"] not in reachable]
    if not sinks:
        add_check(report, "graph_integrity", "Graph integrity", "fail", "no output or preview node found")
    elif len(reachable) == 0:
        add_check(report, "graph_integrity", "Graph integrity", "fail", "no node reaches an output")
    elif unreachable:
        add_check(
            report,
            "graph_integrity",
            "Graph integrity",
            "warn",
            "nodes not connected to an output: " + ", ".join(unreachable),
        )
    else:
        add_check(report, "graph_integrity", "Graph integrity", "pass", "all nodes reach an output")

    if server_response_path:
        try:
            response = load_json_file(server_response_path)
            if not isinstance(response, dict):
                add_check(report, "prompt_validation", "Prompt validation response", "warn", "response is not a JSON object")
            elif response.get("error") or response.get("node_errors"):
                details = response.get("error") or response.get("node_errors")
                add_check(
                    report,
                    "prompt_validation",
                    "Prompt validation response",
                    "fail",
                    "ComfyUI rejected the prompt: " + json.dumps(details, sort_keys=True),
                )
            elif response.get("prompt_id"):
                detail = f"prompt accepted with id {response['prompt_id']}"
                if schema is None:
                    detail += "; V3 also requires supplied object_info"
                add_check(
                    report,
                    "prompt_validation",
                    "Prompt validation response",
                    "pass",
                    detail,
                )
            else:
                add_check(
                    report,
                    "prompt_validation",
                    "Prompt validation response",
                    "warn",
                    "response has no prompt_id and no error; V3 cannot be assigned",
                )
        except Exception as error:
            add_check(report, "prompt_validation", "Prompt validation response", "fail", str(error))
    else:
        add_check(
            report,
            "prompt_validation",
            "Prompt validation response",
            "skip",
            "no server response supplied; V3 cannot be assigned",
        )

    failed = any(check["result"] == "fail" for check in report["checks"])
    structural_ok = all(
        check["result"] in ("pass", "skip", "warn")
        for check in report["checks"]
        if check["id"] in STRUCTURAL_CHECKS
    )
    schema_ok = schema is not None and all(
        check["result"] in ("pass", "skip", "warn")
        for check in report["checks"]
        if check["id"] in SCHEMA_CHECKS
    )
    response_ok = any(
        check["id"] == "prompt_validation" and check["result"] == "pass"
        for check in report["checks"]
    )
    if failed:
        report["status"] = "V0"
    elif response_ok and schema is not None:
        report["status"] = "V3"
    elif structural_ok and schema_ok:
        report["status"] = "V2"
    elif structural_ok:
        report["status"] = "V1"
    report["summary"] = (
        f"status {report['status']}; "
        f"{len(report['errors'])} errors; {len(report['warnings'])} warnings"
    )
    return report


def markdown_summary(report: Dict[str, Any]) -> str:
    lines = [
        f"Validation status: {report['status']}",
        f"Workflow format: {report['workflow']['format']}",
        report["summary"],
        "",
        "| Check | Result | Detail |",
        "|---|---|---|",
    ]
    for check in report["checks"]:
        detail = check["detail"].replace("|", "\\|")
        lines.append(f"| {check['name']} | {check['result']} | {detail} |")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate ComfyUI workflow JSON")
    parser.add_argument("--workflow", required=True)
    parser.add_argument("--object-info")
    parser.add_argument("--server-response")
    parser.add_argument("--model-compat")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--out")
    args = parser.parse_args()
    report = validate_graph(args.workflow, args.object_info, args.server_response, args.model_compat)
    rendered = json.dumps(report, indent=2, sort_keys=True) if args.json else markdown_summary(report)
    if args.out:
        Path(args.out).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if report["errors"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
