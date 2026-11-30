#!/usr/bin/env python3
"""Workflow JSON format detection and normalization."""

import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


METADATA_KEYS = (
    "id",
    "revision",
    "last_node_id",
    "last_link_id",
    "version",
    "config",
    "extra",
    "groups",
)


def to_int(value: Any) -> Optional[int]:
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, float) and value.is_integer():
        return int(value)
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return None
        try:
            return int(text)
        except ValueError:
            return None
    return None


def detect_format(payload: Any) -> str:
    if not isinstance(payload, dict):
        return "unknown"
    if isinstance(payload.get("nodes"), list):
        return "ui"
    if payload and all(
        isinstance(node, dict) and "class_type" in node for node in payload.values()
    ):
        return "api"
    return "unknown"


def parse_ui_link(item: Any) -> Optional[Dict[str, Any]]:
    if isinstance(item, dict):
        link_id = item.get("id")
        source = item.get("origin_id", item.get("origin_node", item.get("source")))
        source_slot = to_int(item.get("origin_slot", item.get("source_slot", item.get("slot", 0))))
        target = item.get("target_id", item.get("target_node", item.get("target")))
        target_slot = to_int(item.get("target_slot"))
        if source_slot is None:
            source_slot = 0
        link_type = item.get("type")
    elif isinstance(item, (list, tuple)) and len(item) >= 5:
        link_id = item[0]
        source = item[1]
        source_slot_raw = item[2]
        target = item[3]
        target_slot_raw = item[4]
        source_slot = to_int(source_slot_raw)
        target_slot = to_int(target_slot_raw)
        if source_slot is None:
            source_slot = 0
        link_type = item[5] if len(item) > 5 else None
    else:
        return None
    if source is None or target is None:
        return None
    return {
        "id": link_id,
        "source": source,
        "source_slot": source_slot,
        "target": target,
        "target_slot": target_slot,
        "type": link_type,
    }


def looks_like_node_id(value: Any, known_ids: Optional[set] = None) -> bool:
    if isinstance(value, bool):
        return False
    if isinstance(value, int):
        return True
    if not isinstance(value, str):
        return False
    text = value.strip()
    if known_ids and text in known_ids:
        return True
    if text.startswith("-"):
        return text[1:].isdigit()
    return text.isdigit()


def api_link_shape(value: Any, known_ids: Optional[set] = None) -> bool:
    if isinstance(value, (list, tuple)):
        if len(value) == 2:
            return looks_like_node_id(value[0], known_ids)
        return (
            len(value) == 1
            and isinstance(value[0], str)
            and looks_like_node_id(value[0], known_ids)
        )
    if isinstance(value, dict):
        return any(key in value for key in ("source", "node", "slot", "source_slot"))
    return False


def api_link_parts(value: Any) -> Tuple[Optional[Any], Optional[int]]:
    if isinstance(value, (list, tuple)) and len(value) == 2:
        source = value[0]
        slot = to_int(value[1])
        if isinstance(source, bool) or not isinstance(source, (str, int)):
            return None, None
        if slot is None or slot < 0:
            return None, None
        return source, slot
    if isinstance(value, dict):
        has_source = "source" in value or "node" in value
        has_slot = "slot" in value or "source_slot" in value
        if not has_source and not has_slot:
            return None, None
        source = value.get("source", value.get("node"))
        slot = to_int(value.get("slot", value.get("source_slot")))
        if isinstance(source, bool) or not isinstance(source, (str, int)):
            return None, None
        if slot is None or slot < 0:
            return None, None
        return source, slot
    return None, None


def parse_api_link(item: Any) -> Optional[Dict[str, Any]]:
    source, slot = api_link_parts(item)
    if source is None or slot is None:
        return None
    return {"source": str(source), "source_slot": slot}


def slot_names(items: Any) -> Tuple[List[str], Dict[int, str]]:
    names: List[str] = []
    slots: Dict[int, str] = {}
    if not isinstance(items, list):
        return names, slots
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            continue
        name = item.get("name") or item.get("localized_name") or "slot_{0}".format(index)
        names.append(name)
        slot = to_int(item.get("slot_index"))
        if slot is None:
            slot = index
        slots[slot] = name
    return names, slots


def widget_names(items: Any) -> List[str]:
    names: List[str] = []
    if not isinstance(items, list):
        return names
    for item in items:
        if not isinstance(item, dict):
            continue
        widget = item.get("widget")
        if isinstance(widget, dict) and widget.get("name"):
            names.append(str(widget["name"]))
    return names


def has_dynamic_slots(items: Any) -> bool:
    if not isinstance(items, list):
        return False
    for item in items:
        if not isinstance(item, dict):
            continue
        if item.get("dynamic") or item.get("dynamic_slots"):
            return True
        if item.get("type") == "*":
            return True
    return False


def collect_definitions(data: Dict[str, Any], errors: List[str]) -> List[Dict[str, Any]]:
    definitions: List[Dict[str, Any]] = []
    seen = set()

    def add_container(container: Any, depth: int) -> None:
        if not isinstance(container, dict):
            return
        subgraphs = container.get("subgraphs")
        if subgraphs is None:
            return
        if not isinstance(subgraphs, list):
            errors.append("subgraph definitions are not a list")
            return
        for subgraph in subgraphs:
            if not isinstance(subgraph, dict):
                errors.append("subgraph definition is not an object")
                continue
            definition_id = subgraph.get("id")
            if not definition_id:
                errors.append("subgraph definition has no id")
                continue
            definition_id = str(definition_id)
            if definition_id in seen:
                errors.append("duplicate subgraph definition id {0}".format(definition_id))
                continue
            seen.add(definition_id)
            record = dict(subgraph)
            record["_depth"] = depth
            definitions.append(record)
            add_container(subgraph.get("definitions"), depth + 1)

    add_container(data.get("definitions"), 0)
    return definitions


def new_features(data: Dict[str, Any]) -> Dict[str, Any]:
    groups = data.get("groups")
    return {
        "subgraphs": 0,
        "nested_subgraphs": 0,
        "reroutes": 0,
        "bypassed_nodes": 0,
        "muted_nodes": 0,
        "converted_widget_inputs": 0,
        "primitive_nodes": 0,
        "virtual_connections": 0,
        "dynamic_slots": 0,
        "groups": len(groups) if isinstance(groups, list) else 0,
        "frontend_metadata": [key for key in METADATA_KEYS if key in data],
    }


def new_support() -> Dict[str, Any]:
    return {"status": "supported", "supported_features": [], "unsupported": [], "notes": []}


def extract_proxy_values(proxy_widgets: Any, nested_nodes: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    values: Dict[str, Any] = {}
    if not isinstance(proxy_widgets, list):
        return values
    for proxy in proxy_widgets:
        if not isinstance(proxy, (list, tuple)) or len(proxy) < 2:
            continue
        node = nested_nodes.get(str(proxy[0]))
        if not node:
            continue
        name = str(proxy[1])
        raw_values = node.get("widget_values")
        names = node.get("widget_names") or []
        if isinstance(raw_values, dict) and name in raw_values:
            value = raw_values[name]
        elif isinstance(raw_values, list) and name in names:
            index = names.index(name)
            value = raw_values[index] if index < len(raw_values) else None
        else:
            value = None
        if value is not None:
            values[name] = value
    return values


def normalize_ui_node(
    raw: Dict[str, Any],
    prefix: str,
    features: Dict[str, Any],
    errors: List[str],
) -> Dict[str, Any]:
    raw_id = raw.get("id")
    if raw_id is None:
        errors.append("node has no id")
        return {}
    raw_key = str(raw_id)
    node_id = prefix + raw_key if prefix else raw_key
    node_type = raw.get("type")
    inputs = raw.get("inputs") or []
    outputs = raw.get("outputs") or []
    input_names, input_slots = slot_names(inputs)
    output_names, output_slots = slot_names(outputs)
    mode = to_int(raw.get("mode"))
    complex_role = None
    synthetic = False
    ui_generated = False

    if node_type in ("Reroute", "RerouteServer", "RerouteClient"):
        features["reroutes"] += 1
        complex_role = "reroute"
        synthetic = True
    elif isinstance(node_type, str) and "Primitive" in node_type:
        features["primitive_nodes"] += 1
        complex_role = "primitive"
        ui_generated = True
    if mode == 4:
        features["bypassed_nodes"] += 1
        complex_role = complex_role or "bypassed"
    elif mode == 2:
        features["muted_nodes"] += 1
        complex_role = complex_role or "muted"
    dynamic_slots = has_dynamic_slots(inputs) or has_dynamic_slots(outputs)
    if dynamic_slots:
        features["dynamic_slots"] += 1

    widget_inputs = inputs if isinstance(inputs, list) else []
    for item in widget_inputs:
        if not isinstance(item, dict):
            continue
        widget = item.get("widget")
        link = to_int(item.get("link"))
        if isinstance(widget, dict) and link is not None and link not in (None, -1):
            features["converted_widget_inputs"] += 1

    properties = raw.get("properties")
    return {
        "id": node_id,
        "raw_id": raw_key,
        "type": node_type,
        "title": raw.get("title", raw.get("name")),
        "input_names": input_names,
        "output_names": output_names,
        "input_slot_names": input_slots,
        "output_slot_names": output_slots,
        "widget_values": raw.get("widgets_values") or [],
        "widget_names": widget_names(inputs),
        "ui": {
            "pos": raw.get("pos"),
            "size": raw.get("size"),
            "mode": mode,
            "flags": raw.get("flags"),
            "properties": properties,
            "order": raw.get("order"),
            "color": raw.get("color"),
            "bgcolor": raw.get("bgcolor"),
        },
        "complex_role": complex_role,
        "synthetic": synthetic,
        "ui_generated": ui_generated,
        "dynamic_slots": dynamic_slots,
        "proxy_widgets": properties.get("proxyWidgets") if isinstance(properties, dict) else None,
    }


def make_boundary_node(
    raw: Dict[str, Any],
    node_id: str,
    definition: Dict[str, Any],
    features: Dict[str, Any],
) -> Dict[str, Any]:
    inputs = definition.get("inputs") or []
    outputs = definition.get("outputs") or raw.get("outputs") or []
    input_names, input_slots = slot_names(inputs)
    output_names, output_slots = slot_names(outputs)
    properties = raw.get("properties")
    return {
        "id": node_id,
        "raw_id": str(raw.get("id")),
        "type": raw.get("type"),
        "title": raw.get("title", definition.get("name")),
        "input_names": input_names,
        "output_names": output_names,
        "input_slot_names": input_slots,
        "output_slot_names": output_slots,
        "widget_values": raw.get("widgets_values") or [],
        "widget_names": widget_names(raw.get("inputs") or []),
        "ui": {
            "pos": raw.get("pos"),
            "size": raw.get("size"),
            "mode": to_int(raw.get("mode")),
            "flags": raw.get("flags"),
            "properties": properties,
            "order": raw.get("order"),
            "color": raw.get("color"),
            "bgcolor": raw.get("bgcolor"),
        },
        "complex_role": "subgraph-boundary",
        "synthetic": True,
        "ui_generated": False,
        "dynamic_slots": False,
        "proxy_widgets": properties.get("proxyWidgets") if isinstance(properties, dict) else None,
        "definition_id": str(definition.get("id")),
        "_depth": definition.get("_depth", 0),
    }


def make_virtual_input_node(
    boundary_id: str,
    index: int,
    item: Dict[str, Any],
    values: Dict[str, Any],
) -> Dict[str, Any]:
    name = item.get("name") or item.get("localized_name") or "input_{0}".format(index)
    kind = item.get("type") or "*"
    return {
        "id": "{0}/input/{1}".format(boundary_id, index),
        "raw_id": "{0}:input:{1}".format(boundary_id, index),
        "type": "SubgraphInput",
        "title": name,
        "input_names": [],
        "output_names": [kind],
        "input_slot_names": {},
        "output_slot_names": {0: kind},
        "widget_values": {name: values.get(name)} if name in values else {},
        "widget_names": [name],
        "ui": {},
        "complex_role": "subgraph-input",
        "synthetic": True,
        "ui_generated": False,
        "proxy_widgets": None,
    }


def parse_ui_scope(
    raw_nodes: Any,
    raw_links: Any,
    prefix: str,
    boundary_id: Optional[str],
    boundary_node: Optional[Dict[str, Any]],
    subgraph: Optional[Dict[str, Any]],
    ancestors: set,
    definitions: List[Dict[str, Any]],
    definitions_by_id: Dict[str, Dict[str, Any]],
    nodes: List[Dict[str, Any]],
    links: List[Dict[str, Any]],
    node_index: Dict[str, Dict[str, Any]],
    errors: List[str],
    features: Dict[str, Any],
    support: Dict[str, Any],
) -> None:
    if not isinstance(raw_nodes, list):
        errors.append("ui nodes are not a list")
        return
    if raw_links is not None and not isinstance(raw_links, list):
        errors.append("ui links are not a list")
        raw_links = []

    scope_nodes: Dict[str, Dict[str, Any]] = {}
    nested_raw_nodes: Dict[str, Dict[str, Any]] = {}
    subgraph_instances: List[Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]] = []

    for raw in raw_nodes:
        if not isinstance(raw, dict):
            continue
        raw_key = str(raw.get("id")) if raw.get("id") is not None else None
        if raw_key is None:
            continue
        node_id = prefix + raw_key if prefix else raw_key
        node_type = raw.get("type")
        definition = definitions_by_id.get(str(node_type)) if node_type else None
        if definition:
            if str(node_type) in ancestors:
                message = "recursive subgraph {0} is unsupported".format(node_type)
                errors.append(message)
                support["unsupported"].append(message)
                continue
            boundary = make_boundary_node(raw, node_id, definition, features)
            node = boundary
            subgraph_instances.append((boundary, definition, raw))
        else:
            node = normalize_ui_node(raw, prefix, features, errors)
            if not node:
                continue
            if node.get("complex_role") in ("reroute", "primitive"):
                support["notes"].append(
                    "{0} nodes are parsed as UI-generated nodes without schema validation".format(
                        node["complex_role"]
                    )
                )
            if node.get("complex_role") in ("bypassed", "muted"):
                support["notes"].append(
                    "{0} nodes are skipped by schema and model checks".format(node["complex_role"])
                )
        scope_nodes[raw_key] = node
        nested_raw_nodes[raw_key] = raw
        nodes.append(node)
        node_index[node["id"]] = node

    virtual_input_nodes: Dict[int, Dict[str, Any]] = {}
    if subgraph and boundary_node:
        virtual_input_id = to_int((subgraph.get("inputNode") or {}).get("id"))
        virtual_output_id = to_int((subgraph.get("outputNode") or {}).get("id"))
        proxy_values = extract_proxy_values(boundary_node.get("proxy_widgets"), nested_raw_nodes)
        for index, item in enumerate(subgraph.get("inputs") or []):
            if isinstance(item, dict):
                node = make_virtual_input_node(boundary_node["id"], index, item, proxy_values)
                virtual_input_nodes[index] = node
                nodes.append(node)
                node_index[node["id"]] = node
        output_names, _ = slot_names(subgraph.get("outputs") or [])
        if not output_names:
            message = "subgraph {0} has no outputs".format(subgraph.get("id"))
            errors.append(message)
            support["unsupported"].append(message)
        if virtual_input_id is None or virtual_output_id is None:
            message = "subgraph {0} has no virtual input/output boundary".format(subgraph.get("id"))
            errors.append(message)
            support["unsupported"].append(message)

    for boundary, definition, raw in subgraph_instances:
        definition_id = str(definition.get("id"))
        child_nodes = definition.get("nodes")
        child_links = definition.get("links")
        if not isinstance(child_nodes, list) or not isinstance(child_links, list):
            message = "subgraph {0} has malformed nodes or links".format(definition_id)
            errors.append(message)
            support["unsupported"].append(message)
            continue
        if boundary.get("_depth", 0) > 0:
            features["nested_subgraphs"] += 1
        features["subgraphs"] += 1
        parse_ui_scope(
            child_nodes,
            child_links,
            boundary["id"] + "/",
            boundary["id"],
            boundary,
            definition,
            ancestors | {definition_id},
            definitions,
            definitions_by_id,
            nodes,
            links,
            node_index,
            errors,
            features,
            support,
        )

    for raw_link in raw_links or []:
        parsed = parse_ui_link(raw_link)
        if not parsed:
            errors.append("unrecognized link entry")
            continue
        source_raw = parsed["source"]
        target_raw = parsed["target"]
        source_node = None
        target_node = None
        source_slot = parsed["source_slot"]
        target_slot = parsed["target_slot"]
        source_type = parsed["type"]

        if subgraph and boundary_node and to_int(source_raw) == to_int(
            (subgraph.get("inputNode") or {}).get("id")
        ):
            index = source_slot if source_slot in virtual_input_nodes else 0
            source_node = virtual_input_nodes.get(index)
            source_slot = 0
            features["virtual_connections"] += 1
        else:
            source_key = str(source_raw)
            candidate = scope_nodes.get(source_key)
            if candidate is None and prefix:
                candidate = node_index.get(prefix + source_key)
            source_node = candidate

        if subgraph and boundary_node and to_int(target_raw) == to_int(
            (subgraph.get("outputNode") or {}).get("id")
        ):
            outputs = subgraph.get("outputs") or []
            index = target_slot if target_slot is not None else 0
            if index < 0 or index >= len(outputs):
                errors.append("subgraph output slot {0} does not exist".format(index))
                continue
            target_node = boundary_node
            output = outputs[index]
            target_slot = index
            target_input = output.get("name") or output.get("localized_name") or "output_{0}".format(index)
            target_slot_name = target_input
            features["virtual_connections"] += 1
        else:
            target_key = str(target_raw)
            candidate = scope_nodes.get(target_key)
            if candidate is None and prefix:
                candidate = node_index.get(prefix + target_key)
            target_node = candidate
            target_input = None
            target_slot_name = None

        if source_node is None or target_node is None:
            errors.append(
                "link endpoint not found: {0} -> {1}".format(source_raw, target_raw)
            )
            continue

        if target_slot_name is None:
            target_slot_name = target_node.get("input_slot_names", {}).get(target_slot)
            target_input = target_slot_name
            if target_slot_name is None:
                names = target_node.get("input_names") or []
                if target_slot is not None and 0 <= target_slot < len(names):
                    target_slot_name = names[target_slot]
                    target_input = target_slot_name
                elif len(names) == 1:
                    target_slot_name = names[0]
                    target_input = names[0]
                else:
                    errors.append(
                        "link target slot {0} does not resolve on node {1}".format(
                            target_slot, target_node["id"]
                        )
                    )
                    continue

        source_type = source_type or source_node.get("output_slot_names", {}).get(source_slot)
        if source_type is None:
            names = source_node.get("output_names") or []
            if 0 <= source_slot < len(names):
                source_type = names[source_slot]

        link_id = parsed.get("id")
        normalized_id = "{0}link:{1}".format(prefix, link_id if link_id is not None else len(links))
        links.append(
            {
                "id": normalized_id,
                "source": source_node["id"],
                "source_slot": source_slot,
                "source_input": None,
                "target": target_node["id"],
                "target_slot": target_slot,
                "target_input": target_input,
                "type": source_type,
            }
        )
        if target_slot_name is None:
            errors.append("link target input name is missing")

    reroute_counts: Dict[str, List[int]] = {}
    for link in links:
        reroute_counts.setdefault(link["source"], [0, 0])[0] += 1
        reroute_counts.setdefault(link["target"], [0, 0])[1] += 1
    for node in nodes:
        if node.get("complex_role") != "reroute":
            continue
        outgoing, incoming = reroute_counts.get(node["id"], [0, 0])
        if outgoing > 1 or incoming > 1:
            message = "reroute node {0} has multiple connections and is unsupported".format(node["id"])
            errors.append(message)
            support["unsupported"].append(message)

    support["supported_features"] = [
        key for key, value in features.items() if isinstance(value, int) and value > 0
    ]
    if support["unsupported"]:
        support["status"] = "unsupported"


def parse_ui(data: Dict[str, Any], errors: List[str]) -> Dict[str, Any]:
    definitions = collect_definitions(data, errors)
    definitions_by_id = {str(item["id"]): item for item in definitions if item.get("id")}
    features = new_features(data)
    support = new_support()
    nodes: List[Dict[str, Any]] = []
    links: List[Dict[str, Any]] = []
    node_index: Dict[str, Dict[str, Any]] = {}

    parse_ui_scope(
        data.get("nodes") or [],
        data.get("links") or [],
        "",
        None,
        None,
        None,
        set(),
        definitions,
        definitions_by_id,
        nodes,
        links,
        node_index,
        errors,
        features,
        support,
    )

    metadata = {key: data[key] for key in METADATA_KEYS if key in data}
    metadata["definitions"] = [
        {
            "id": str(item.get("id")),
            "name": item.get("name"),
            "depth": item.get("_depth", 0),
            "nodes": len(item.get("nodes") or []),
            "links": len(item.get("links") or []),
            "inputs": [slot.get("name") for slot in item.get("inputs") or [] if isinstance(slot, dict)],
            "outputs": [slot.get("name") for slot in item.get("outputs") or [] if isinstance(slot, dict)],
        }
        for item in definitions
    ]
    return {
        "format": "ui",
        "nodes": nodes,
        "links": links,
        "features": features,
        "support": support,
        "metadata": metadata,
    }


def parse_api(data: Dict[str, Any], errors: List[str]) -> Dict[str, Any]:
    nodes: List[Dict[str, Any]] = []
    links: List[Dict[str, Any]] = []
    known_ids = {str(raw_id) for raw_id in data}
    for raw_id, raw in data.items():
        if not isinstance(raw, dict):
            errors.append("api node {0} is not an object".format(raw_id))
            continue
        raw_inputs = raw.get("inputs") or {}
        if not isinstance(raw_inputs, dict):
            errors.append("api node {0} inputs is not an object".format(raw_id))
            raw_inputs = {}
        input_names: List[str] = []
        widget_values: Dict[str, Any] = {}
        for name, value in raw_inputs.items():
            if api_link_shape(value, known_ids):
                parsed = parse_api_link(value)
                if not parsed:
                    errors.append(
                        "api node {0} input {1} has a malformed link reference".format(raw_id, name)
                    )
                    widget_values[name] = value
                    continue
                links.append(
                    {
                        "id": "api:{0}:{1}".format(raw_id, name),
                        "source": str(parsed["source"]),
                        "source_slot": parsed["source_slot"],
                        "source_input": None,
                        "target": str(raw_id),
                        "target_slot": None,
                        "target_input": name,
                        "type": None,
                    }
                )
                input_names.append(name)
                continue
            widget_values[name] = value
        class_type = raw.get("class_type")
        nodes.append(
            {
                "id": str(raw_id),
                "raw_id": str(raw_id),
                "type": class_type,
                "title": None,
                "input_names": input_names,
                "output_names": [],
                "input_slot_names": {},
                "output_slot_names": {},
                "widget_values": widget_values,
                "widget_names": list(widget_values),
                "ui": {"properties": raw.get("_meta")},
                "complex_role": None,
                "synthetic": False,
                "ui_generated": False,
                "proxy_widgets": None,
            }
        )
    features = new_features({})
    support = new_support()
    return {
        "format": "api",
        "nodes": nodes,
        "links": links,
        "features": features,
        "support": support,
        "metadata": {},
    }


def parse_workflow(data: Any, source: str = None) -> Dict[str, Any]:
    errors: List[str] = []
    kind = detect_format(data)
    if kind == "ui":
        graph = parse_ui(data, errors)
    elif kind == "api":
        graph = parse_api(data, errors)
    else:
        errors.append("unrecognized workflow format")
        graph = {
            "format": "unknown",
            "nodes": [],
            "links": [],
            "features": new_features({}),
            "support": new_support(),
            "metadata": {},
        }
    graph["parse_errors"] = errors
    graph["errors"] = errors
    graph["source"] = source
    return graph


def load_workflow(path: str) -> Dict[str, Any]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return parse_workflow(data, str(path))


def main(argv: List[str]) -> int:
    if len(argv) != 2:
        print("usage: workflow_format.py WORKFLOW.json", file=sys.stderr)
        return 2
    path = Path(argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print("error: {0}".format(exc), file=sys.stderr)
        return 1
    graph = parse_workflow(data, str(path))
    print(json.dumps(graph, indent=2, sort_keys=True))
    return 1 if graph.get("parse_errors") else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
