import argparse
import json
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional

PRIMITIVE_TYPES = {"INT", "FLOAT", "STRING", "BOOLEAN", "COMBO"}


def fetch_object_info(url: Optional[str] = None, timeout: float = 10.0) -> Dict[str, Any]:
    target = url or "http://127.0.0.1:8188/object_info"
    with urllib.request.urlopen(target, timeout=timeout) as response:
        payload = json.loads(response.read().decode("utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("object_info response is not a JSON object")
    return payload


def save_object_info(payload: Dict[str, Any], path: str) -> None:
    Path(path).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def load_object_info(path: Optional[str] = None, payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    if payload is None:
        if not path:
            raise ValueError("provide path or payload")
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("object_info payload is not a JSON object")
    nodes: Dict[str, Dict[str, Any]] = {}
    for node_type, raw in payload.items():
        if not isinstance(raw, dict):
            continue
        nodes[str(node_type)] = normalize_node(str(node_type), raw)
    return {
        "source": path,
        "nodes": nodes,
        "count": len(nodes),
    }


def normalize_node(node_type: str, raw: Dict[str, Any]) -> Dict[str, Any]:
    raw_input = raw.get("input") if isinstance(raw.get("input"), dict) else {}
    required: Dict[str, Dict[str, Any]] = {}
    optional: Dict[str, Dict[str, Any]] = {}
    for name, spec in (raw_input.get("required") or {}).items():
        required[str(name)] = normalize_input(spec)
    for name, spec in (raw_input.get("optional") or {}).items():
        optional[str(name)] = normalize_input(spec)
    raw_output = raw.get("output") or []
    raw_output_names = raw.get("output_name") or []
    if not isinstance(raw_output, list):
        raw_output = []
    if not isinstance(raw_output_names, list):
        raw_output_names = []
    return {
        "type": node_type,
        "required": required,
        "optional": optional,
        "output": [str(item) for item in raw_output],
        "output_name": [str(item) for item in raw_output_names],
        "output_node": bool(raw.get("output_node", False)),
        "python_module": raw.get("python_module"),
    }


def normalize_input(spec: Any) -> Dict[str, Any]:
    result: Dict[str, Any] = {"type": "UNKNOWN", "options": None, "default": None}
    if isinstance(spec, str):
        result["type"] = spec
        return result
    if not isinstance(spec, (list, tuple)) or not spec:
        return result
    first = spec[0]
    if isinstance(first, (list, tuple)):
        result["type"] = "COMBO"
        result["options"] = [str(option) for option in first]
        return result
    if isinstance(first, str):
        result["type"] = first
    if len(spec) > 1 and isinstance(spec[1], dict):
        extra = spec[1]
        if "options" in extra and isinstance(extra["options"], list):
            result["options"] = [str(option) for option in extra["options"]]
        if "default" in extra:
            result["default"] = extra["default"]
    return result


def widget_order(spec: Dict[str, Any]) -> List[str]:
    order: List[str] = []
    for name, item in spec["required"].items():
        if item["type"] in PRIMITIVE_TYPES:
            order.append(name)
    for name, item in spec["optional"].items():
        if item["type"] in PRIMITIVE_TYPES:
            order.append(name)
    return order


def node_spec(schema: Dict[str, Any], node_type: str) -> Optional[Dict[str, Any]]:
    return schema.get("nodes", {}).get(node_type)


def main() -> None:
    parser = argparse.ArgumentParser(description="Read ComfyUI node definitions")
    sub = parser.add_subparsers(dest="command", required=True)
    fetch = sub.add_parser("fetch")
    fetch.add_argument("--url")
    fetch.add_argument("--out", required=True)
    fetch.add_argument("--timeout", type=float, default=10.0)
    inspect = sub.add_parser("inspect")
    inspect.add_argument("--file", required=True)
    inspect.add_argument("--node")
    args = parser.parse_args()
    if args.command == "fetch":
        payload = fetch_object_info(args.url, args.timeout)
        save_object_info(payload, args.out)
        print(f"saved {len(payload)} node definitions to {args.out}")
        return
    schema = load_object_info(path=args.file)
    if args.node:
        spec = node_spec(schema, args.node)
        if spec is None:
            print(f"node not found: {args.node}")
            raise SystemExit(1)
        print(json.dumps(spec, indent=2, sort_keys=True))
        return
    print(json.dumps({"source": schema["source"], "count": schema["count"]}, indent=2))


if __name__ == "__main__":
    main()
