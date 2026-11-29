import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Optional


def detect_format(payload: Any) -> str:
    if not isinstance(payload, dict):
        return "unknown"
    if "nodes" in payload and isinstance(payload["nodes"], list):
        return "ui"
    if payload and all(
        isinstance(value, dict) and "class_type" in value
        for value in payload.values()
    ):
        return "api"
    return "unknown"


def load_workflow(path: str) -> Dict[str, Any]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return parse_workflow(data, source=path)


def parse_workflow(data: Any, source: Optional[str] = None) -> Dict[str, Any]:
    fmt = detect_format(data)
    errors: List[str] = []
    if fmt == "ui":
        graph = parse_ui(data, errors)
    elif fmt == "api":
        graph = parse_api(data, errors)
    else:
        graph = {
            "format": "unknown",
            "nodes": [],
            "links": [],
            "metadata": {},
            "errors": ["top-level JSON is neither UI workflow nor API prompt format"],
        }
    graph["source"] = source
    return graph


def parse_ui(data: Dict[str, Any], errors: List[str]) -> Dict[str, Any]:
    nodes: List[Dict[str, Any]] = []
    nodes_by_key: Dict[str, Dict[str, Any]] = {}
    for index, raw in enumerate(data.get("nodes", [])):
        if not isinstance(raw, dict):
            errors.append(f"node at position {index} is not an object")
            continue
        node_id = raw.get("id")
        node_type = raw.get("type")
        if node_id is None:
            errors.append(f"node at position {index} has no id")
            continue
        if not node_type:
            errors.append(f"node {node_id} has no type")
            continue
        key = str(node_id)
        raw_inputs = raw.get("inputs") or []
        raw_outputs = raw.get("outputs") or []
        input_names: List[str] = []
        input_links: Dict[str, Optional[str]] = {}
        output_names: List[str] = []
        for slot, item in enumerate(raw_inputs):
            if not isinstance(item, dict) or not item.get("name"):
                errors.append(f"node {node_id} has an unnamed input at slot {slot}")
                continue
            name = str(item["name"])
            slot_index = item.get("slot_index", slot)
            input_names.append(name)
            link = item.get("link")
            input_links[name] = None if link in (None, -1) else str(link)
        for slot, item in enumerate(raw_outputs):
            if not isinstance(item, dict) or not item.get("name"):
                errors.append(f"node {node_id} has an unnamed output at slot {slot}")
                continue
            output_names.append(str(item["name"]))
        widgets_values = raw.get("widgets_values", [])
        node = {
            "id": key,
            "type": str(node_type),
            "title": raw.get("title"),
            "input_names": input_names,
            "output_names": output_names,
            "widget_values": widgets_values if isinstance(widgets_values, list) else [],
            "ui": {
                key_name: raw.get(key_name)
                for key_name in ("pos", "size", "mode", "flags", "properties")
                if key_name in raw
            },
        }
        nodes.append(node)
        nodes_by_key[key] = node

    links: List[Dict[str, Any]] = []
    for index, raw_link in enumerate(data.get("links") or []):
        parsed = parse_ui_link(raw_link)
        if parsed is None:
            errors.append(f"link at position {index} is malformed")
            continue
        target_node = nodes_by_key.get(parsed["target"])
        target_input = None
        if target_node is not None:
            slot = parsed["target_slot"]
            names = target_node["input_names"]
            if isinstance(slot, int) and 0 <= slot < len(names):
                target_input = names[slot]
            else:
                errors.append(
                    f"link {parsed['id']} target slot {slot} is out of range for node {parsed['target']}"
                )
        parsed["target_input"] = target_input
        links.append(parsed)

    metadata = {
        key: data[key]
        for key in ("last_node_id", "last_link_id", "version", "config", "extra", "groups")
        if key in data
    }
    return {
        "format": "ui",
        "nodes": nodes,
        "links": links,
        "metadata": metadata,
        "errors": errors,
    }


def parse_ui_link(raw_link: Any) -> Optional[Dict[str, Any]]:
    if isinstance(raw_link, (list, tuple)) and len(raw_link) >= 6:
        return {
            "id": str(raw_link[0]),
            "source": str(raw_link[1]),
            "source_slot": to_int(raw_link[2]),
            "target": str(raw_link[3]),
            "target_slot": to_int(raw_link[4]),
            "type": raw_link[5],
        }
    if isinstance(raw_link, dict):
        link_id = raw_link.get("id")
        source = raw_link.get("origin_node", raw_link.get("source"))
        target = raw_link.get("target_node", raw_link.get("target"))
        source_slot = raw_link.get("origin_slot", raw_link.get("source_slot"))
        target_slot = raw_link.get("target_slot", raw_link.get("slot"))
        if None in (link_id, source, target, source_slot, target_slot):
            return None
        return {
            "id": str(link_id),
            "source": str(source),
            "source_slot": to_int(source_slot),
            "target": str(target),
            "target_slot": to_int(target_slot),
            "type": raw_link.get("type"),
        }
    return None


def parse_api(data: Dict[str, Any], errors: List[str]) -> Dict[str, Any]:
    nodes: List[Dict[str, Any]] = []
    links: List[Dict[str, Any]] = []
    for raw_id, raw in data.items():
        if not isinstance(raw, dict) or not raw.get("class_type"):
            errors.append(f"node {raw_id} has no class_type")
            continue
        key = str(raw_id)
        inputs = raw.get("inputs") or {}
        if not isinstance(inputs, dict):
            errors.append(f"node {key} inputs are not an object")
            inputs = {}
        input_names: List[str] = []
        widget_values: Dict[str, Any] = {}
        for name, value in inputs.items():
            input_names.append(str(name))
            if is_link_ref(value):
                source, source_slot = value
                links.append(
                    {
                        "id": f"api-{source}-{source_slot}-{key}-{name}",
                        "source": str(source),
                        "source_slot": int(source_slot),
                        "target": key,
                        "target_slot": None,
                        "target_input": str(name),
                        "type": None,
                    }
                )
            else:
                widget_values[str(name)] = value
        meta = raw.get("_meta") if isinstance(raw.get("_meta"), dict) else {}
        nodes.append(
            {
                "id": key,
                "type": str(raw["class_type"]),
                "title": meta.get("title"),
                "input_names": input_names,
                "output_names": [],
                "widget_values": widget_values,
                "ui": None,
                "api": {name: value for name, value in raw.items() if name != "inputs"},
            }
        )
    metadata = {}
    return {
        "format": "api",
        "nodes": nodes,
        "links": links,
        "metadata": metadata,
        "errors": errors,
    }


def is_link_ref(value: Any) -> bool:
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        return False
    source, slot = value
    if isinstance(source, bool) or not isinstance(source, (str, int)):
        return False
    if isinstance(slot, bool) or not isinstance(slot, int):
        return False
    return True


def to_int(value: Any) -> Optional[int]:
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, str) and value.isdigit():
        return int(value)
    return None


def render_summary(graph: Dict[str, Any], source: str) -> str:
    lines = [
        f"Workflow: {source}",
        f"Format: {graph['format']}",
        f"Nodes: {len(graph['nodes'])}",
        f"Links: {len(graph['links'])}",
        f"Parser errors: {len(graph['errors'])}",
    ]
    lines.extend(graph["errors"])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Read and normalize ComfyUI workflow JSON")
    parser.add_argument("path")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    graph = load_workflow(args.path)
    rendered = (
        json.dumps(graph, indent=2, sort_keys=True)
        if args.json
        else render_summary(graph, args.path)
    )
    print(rendered)
    if graph["errors"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
