import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RULES_PATH = ROOT / "knowledge" / "hardware_fit_rules.json"
EVIDENCE_TIERS = {"E0", "E1", "E2", "E3", "E4"}
FIT_TIERS = {"F0", "F1", "F2"}
TASKS = {"text-to-image", "image-edit", "upscale", "video", "other"}
PRESSURE_LEVELS = ["light", "standard", "heavy", "very-heavy"]
BACKEND_PROFILES = {"auto", "cuda", "mps", "rocm", "cpu", "other", "unknown"}
MPS_MARKERS = ("apple m1", "apple m2", "apple m3", "apple m4", "apple m5", "apple m")
MACOS_MARKERS = ("macos", "mac os")
CUDA_MARKERS = ("nvidia", "geforce", "rtx", "gtx", "quadro", "cuda")
ROCM_MARKERS = ("amd", "radeon", "rocm")
CPU_MARKERS = ("cpu only", "cpu-only", "cpu")
VERDICT_RANK = {"fits": 0, "tight": 1, "unknown": 2, "over-budget": 3, "incompatible": 4}


def template() -> Dict[str, Any]:
    return {
        "schema_version": "1.0",
        "request_id": "fit-new",
        "hardware": {
            "gpu_name": None,
            "vram_gb": None,
            "available_vram_gb": None,
            "system_ram_gb": None,
            "os": None,
            "install_type": None,
            "backend_profile": "auto",
            "peak_vram_gb": None,
            "precision_support": [],
            "installed_loaders": [],
            "evidence": "E0",
            "source": None,
        },
        "workload": {
            "task": "text-to-image",
            "width": None,
            "height": None,
            "batch_size": 1,
            "frames": None,
            "tiled_vae": False,
            "tiled_diffusion": False,
        },
        "candidates": [],
    }


def new_request(path: str) -> None:
    Path(path).write_text(json.dumps(template(), indent=2) + "\n", encoding="utf-8")


def load_rules(path: Optional[str] = None) -> Dict[str, Any]:
    rules_path = Path(path) if path else DEFAULT_RULES_PATH
    return json.loads(rules_path.read_text(encoding="utf-8"))


def is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def is_positive_number(value: Any) -> bool:
    return is_number(value) and value > 0


def resolve_backend_profile(hardware: Dict[str, Any]) -> Tuple[str, str]:
    requested = hardware.get("backend_profile", "auto")
    if requested not in ("auto", None) and requested in BACKEND_PROFILES:
        return str(requested), "request"
    gpu_name = str(hardware.get("gpu_name") or "").lower()
    operating_system = str(hardware.get("os") or "").lower()
    if any(marker in gpu_name for marker in MPS_MARKERS) or any(
        marker in operating_system for marker in MACOS_MARKERS
    ):
        return "mps", "inferred"
    if any(marker in gpu_name for marker in CUDA_MARKERS):
        return "cuda", "inferred"
    if any(marker in gpu_name for marker in ROCM_MARKERS):
        return "rocm", "inferred"
    if any(marker in gpu_name or marker in operating_system for marker in CPU_MARKERS):
        return "cpu", "inferred"
    return "unknown", "inferred"


def backend_details(profile: str, rules: Dict[str, Any]) -> Dict[str, Any]:
    configured = rules.get("backend_profiles", {})
    details = configured.get(profile) if isinstance(configured, dict) else None
    if not isinstance(details, dict):
        details = {}
    adjustments = details.get("vram_adjustments", {})
    if not isinstance(adjustments, dict):
        adjustments = {}
    low = adjustments.get("low", 0)
    high = adjustments.get("high", 0)
    if not is_number(low):
        low = 0
    if not is_number(high):
        high = 0
    notes = details.get("notes", [])
    if not isinstance(notes, list) or any(not isinstance(note, str) for note in notes):
        notes = []
    return {
        "profile": profile,
        "label": details.get("label", profile),
        "memory_model": details.get("memory_model", "unknown"),
        "vram_adjustments": {"low": float(low), "high": float(high)},
        "notes": list(notes),
    }


def validate_request(data: Any) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []
    if not isinstance(data, dict):
        return ["request root is not an object"], warnings
    for field in ("schema_version", "request_id", "hardware", "workload", "candidates"):
        if field not in data:
            errors.append(f"missing field {field}")
    if errors:
        return errors, warnings
    if data.get("schema_version") != "1.0":
        errors.append("schema_version must be 1.0")
    if not isinstance(data.get("request_id"), str) or not data["request_id"].strip():
        errors.append("request_id must be a non-empty string")

    hardware = data.get("hardware")
    if not isinstance(hardware, dict):
        errors.append("hardware must be an object")
        hardware = {}
    if not is_positive_number(hardware.get("vram_gb")):
        errors.append("hardware.vram_gb must be a positive number")
    for field in ("available_vram_gb", "system_ram_gb", "peak_vram_gb"):
        value = hardware.get(field)
        if value is not None and not is_positive_number(value):
            errors.append(f"hardware.{field} must be a positive number or null")
    backend_profile = hardware.get("backend_profile", "auto")
    if backend_profile not in BACKEND_PROFILES:
        errors.append("hardware.backend_profile must be a supported backend profile")
    available = hardware.get("available_vram_gb")
    vram = hardware.get("vram_gb")
    if is_positive_number(available) and is_positive_number(vram) and available > vram:
        warnings.append("hardware.available_vram_gb exceeds hardware.vram_gb")
    for field in ("gpu_name", "os", "install_type", "source"):
        value = hardware.get(field)
        if value is not None and not isinstance(value, str):
            errors.append(f"hardware.{field} must be a string or null")
    for field in ("precision_support", "installed_loaders"):
        value = hardware.get(field, [])
        if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
            errors.append(f"hardware.{field} must be an array of strings")
    if hardware.get("evidence") not in EVIDENCE_TIERS:
        errors.append("hardware.evidence must be an E-tier")
    elif hardware.get("evidence") not in ("E3", "E4"):
        warnings.append("hardware evidence is not a local or user-run source")

    workload = data.get("workload")
    if not isinstance(workload, dict):
        errors.append("workload must be an object")
        workload = {}
    if workload.get("task") not in TASKS:
        errors.append("workload.task must be text-to-image, image-edit, upscale, video or other")
    for field in ("width", "height", "frames"):
        value = workload.get(field)
        if value is not None and (not isinstance(value, int) or isinstance(value, bool) or value < 1):
            errors.append(f"workload.{field} must be a positive integer or null")
    batch_size = workload.get("batch_size")
    if not isinstance(batch_size, int) or isinstance(batch_size, bool) or batch_size < 1:
        errors.append("workload.batch_size must be a positive integer")
    for field in ("tiled_vae", "tiled_diffusion"):
        if not isinstance(workload.get(field), bool):
            errors.append(f"workload.{field} must be a boolean")

    candidates = data.get("candidates")
    if not isinstance(candidates, list) or not candidates:
        errors.append("candidates must be a non-empty array")
        return errors, warnings
    for index, candidate in enumerate(candidates):
        if not isinstance(candidate, dict):
            errors.append(f"candidate at position {index} is not an object")
            continue
        label = str(candidate.get("id", index))
        identifier = candidate.get("id")
        if not isinstance(identifier, str) or not identifier.strip():
            errors.append(f"candidate {label} has no id")
        for field in ("name", "family", "format", "loader", "required_precision", "source"):
            value = candidate.get(field)
            if value is not None and not isinstance(value, str):
                errors.append(f"candidate {label}.{field} must be a string or null")
        size_class = candidate.get("size_class")
        if size_class is not None and size_class not in {
            "small",
            "medium",
            "large",
            "video",
            "upscale",
        }:
            errors.append(f"candidate {label}.size_class is not supported")
        for field in ("vram_required_gb", "vram_recommended_gb"):
            value = candidate.get(field)
            if value is not None and not is_positive_number(value):
                errors.append(f"candidate {label}.{field} must be a positive number or null")
        required = candidate.get("vram_required_gb")
        recommended = candidate.get("vram_recommended_gb")
        if is_positive_number(required) and is_positive_number(recommended) and recommended < required:
            errors.append(f"candidate {label}.vram_recommended_gb is below vram_required_gb")
        installed = candidate.get("installed")
        if installed is not None and not isinstance(installed, bool):
            errors.append(f"candidate {label}.installed must be a boolean or null")
        if candidate.get("evidence", "E0") not in EVIDENCE_TIERS:
            errors.append(f"candidate {label}.evidence must be an E-tier")
        required_precision = candidate.get("required_precision")
        precision_support = hardware.get("precision_support", [])
        if (
            isinstance(required_precision, str)
            and isinstance(precision_support, list)
            and precision_support
            and required_precision not in precision_support
        ):
            warnings.append(f"candidate {label} requires precision not listed as supported")
        installed_loaders = hardware.get("installed_loaders", [])
        loader = candidate.get("loader")
        if (
            isinstance(loader, str)
            and isinstance(installed_loaders, list)
            and installed_loaders
            and loader not in installed_loaders
        ):
            warnings.append(f"candidate {label} loader is not confirmed installed")
        if installed is not True:
            warnings.append(f"candidate {label} is not confirmed installed")
    return errors, warnings


def pressure_index(level: str) -> int:
    return PRESSURE_LEVELS.index(level) if level in PRESSURE_LEVELS else 1


def raise_pressure(level: str, target: str) -> str:
    if pressure_index(target) > pressure_index(level):
        return target
    return level


def assess_workload(workload: Dict[str, Any], rules: Dict[str, Any], warnings: List[str]) -> Dict[str, Any]:
    task_defaults = rules.get("task_defaults", {})
    level = task_defaults.get(workload.get("task"), "standard")
    if level not in PRESSURE_LEVELS:
        level = "standard"
    reasons = [f"task {workload.get('task')} starts at {level}"]

    width = workload.get("width")
    height = workload.get("height")
    if is_number(width) and is_number(height) and width > 0 and height > 0:
        megapixels = width * height / 1000000
        if megapixels >= 4:
            level = raise_pressure(level, "very-heavy")
            reasons.append(f"{megapixels:.2f} MP output raises pressure")
            if not workload.get("tiled_vae") and not workload.get("tiled_diffusion"):
                warnings.append("large output has no tiled decode or tiled diffusion plan")
        elif megapixels >= 1.5:
            level = raise_pressure(level, "heavy")
            reasons.append(f"{megapixels:.2f} MP output raises pressure")
        elif megapixels < 0.5 and level == "standard":
            level = "light"
            reasons.append(f"{megapixels:.2f} MP output lowers pressure")
    else:
        warnings.append("workload dimensions are missing; VRAM pressure is incomplete")

    batch_size = workload.get("batch_size", 1)
    if isinstance(batch_size, int) and batch_size > 1:
        level = raise_pressure(level, "heavy")
        reasons.append(f"latent batch size {batch_size} raises pressure")
    frames = workload.get("frames")
    if isinstance(frames, int) and frames > 1:
        level = raise_pressure(level, "heavy")
        reasons.append(f"{frames} frames raise pressure")
        if frames > 8:
            level = raise_pressure(level, "very-heavy")
            reasons.append(f"{frames} frames raise pressure to the highest band")
    if workload.get("tiled_vae") or workload.get("tiled_diffusion"):
        reasons.append("tiling is planned, which lowers decode or diffusion peak pressure")

    return {"level": level, "reasons": reasons}


def heuristic_band(
    size_class: Optional[str],
    level: str,
    rules: Dict[str, Any],
    backend_profile: str = "auto",
) -> Optional[Tuple[float, float]]:
    size_bands = rules.get("size_bands", {})
    adjustments = rules.get("pressure_adjustments", {})
    base = size_bands.get(size_class) if size_class else None
    adjustment = adjustments.get(level)
    if not isinstance(base, dict) or not isinstance(adjustment, dict):
        return None
    low = base.get("low")
    high = base.get("high")
    low_adjustment = adjustment.get("low", 0)
    high_adjustment = adjustment.get("high", 0)
    backend_adjustment = backend_details(backend_profile, rules)["vram_adjustments"]
    if not all(is_number(value) for value in (low, high, low_adjustment, high_adjustment)):
        return None
    return (
        float(low) + float(low_adjustment) + backend_adjustment["low"],
        float(high) + float(high_adjustment) + backend_adjustment["high"],
    )


def assess_candidate(
    candidate: Dict[str, Any],
    pressure_level: str,
    available_vram: float,
    rules: Dict[str, Any],
    backend_profile: str = "auto",
) -> Dict[str, Any]:
    identifier = str(candidate.get("id"))
    required_precision = candidate.get("required_precision")
    support = []
    if isinstance(required_precision, str):
        support = candidate.get("_precision_support", [])
    if isinstance(required_precision, str) and isinstance(support, list) and support and required_precision not in support:
        return {
            "id": identifier,
            "verdict": "incompatible",
            "fit_tier": "F2",
            "estimate_basis": "precision support supplied by user",
            "vram_low_gb": None,
            "vram_high_gb": None,
            "notes": [f"required precision {required_precision} is not listed as supported"],
        }

    required = candidate.get("vram_required_gb")
    notes: List[str] = []
    if is_positive_number(required):
        estimate = float(required)
        fit_tier = "F2"
        basis = "supplied model requirement"
        recommended = candidate.get("vram_recommended_gb")
        if is_positive_number(recommended):
            if available_vram >= float(recommended):
                verdict = "fits"
                notes.append("available VRAM meets the supplied recommendation")
            elif available_vram >= estimate:
                verdict = "tight"
                notes.append("available VRAM meets the minimum but not the supplied recommendation")
            else:
                verdict = "over-budget"
                notes.append("available VRAM is below the supplied minimum")
        elif available_vram >= estimate:
            verdict = "tight"
            notes.append("only a supplied minimum is known; no recommendation was supplied")
        else:
            verdict = "over-budget"
            notes.append("available VRAM is below the supplied minimum")
        return {
            "id": identifier,
            "verdict": verdict,
            "fit_tier": fit_tier,
            "estimate_basis": basis,
            "vram_low_gb": estimate,
            "vram_high_gb": estimate,
            "notes": notes,
        }

    band = heuristic_band(candidate.get("size_class"), pressure_level, rules, backend_profile)
    if band is None:
        return {
            "id": identifier,
            "verdict": "unknown",
            "fit_tier": "F0",
            "estimate_basis": "no requirement and no usable size class",
            "vram_low_gb": None,
            "vram_high_gb": None,
            "notes": ["supply an exact model file, quantization, and requirement or size class"],
        }
    low, high = band
    if available_vram >= high:
        verdict = "fits"
    elif available_vram >= low:
        verdict = "tight"
    else:
        verdict = "over-budget"
    notes.append("planning band only; not a measured or compatibility claim")
    return {
        "id": identifier,
        "verdict": verdict,
        "fit_tier": "F1",
        "estimate_basis": "heuristic planning band",
        "vram_low_gb": low,
        "vram_high_gb": high,
        "notes": notes,
    }


def next_user_facts(data: Dict[str, Any], assessments: List[Dict[str, Any]], warnings: List[str], backend_profile: str = "auto") -> List[str]:
    facts: List[str] = []
    hardware = data.get("hardware", {})
    if backend_profile == "mps" and not is_positive_number(hardware.get("peak_vram_gb")):
        facts.append("Confirm peak unified-memory pressure during a real ComfyUI run")
    if hardware.get("evidence") not in ("E3", "E4"):
        facts.append("Confirm GPU name and total VRAM from local system information")
    if hardware.get("available_vram_gb") is None:
        facts.append("Confirm typical free VRAM at run time if the desktop UI is open")
    if any(item["verdict"] == "unknown" for item in assessments):
        facts.append("Supply exact model files, quantizations, and supplied VRAM requirements")
    if any(item["verdict"] == "incompatible" for item in assessments):
        facts.append("Confirm supported precision or choose a compatible quantization")
    if any(candidate.get("installed") is not True for candidate in data.get("candidates", [])):
        facts.append("Confirm which candidate model files and loader nodes are installed")
    if any("tiled" in warning for warning in warnings):
        facts.append("Confirm whether tiled VAE or tiled diffusion is planned")
    unique: List[str] = []
    for fact in facts:
        if fact not in unique:
            unique.append(fact)
    return unique


def assess_request(data: Dict[str, Any], rules: Dict[str, Any], warnings: List[str]) -> Dict[str, Any]:
    hardware = data.get("hardware", {})
    workload = data.get("workload", {})
    available = hardware.get("available_vram_gb")
    if not is_positive_number(available):
        available = hardware.get("vram_gb")
    available_vram = float(available)
    profile, profile_source = resolve_backend_profile(hardware)
    backend = backend_details(profile, rules)
    backend["profile_source"] = profile_source
    if profile == "mps" and is_positive_number(hardware.get("system_ram_gb")):
        if is_positive_number(hardware.get("vram_gb")) and float(hardware["vram_gb"]) > float(hardware["system_ram_gb"]):
            warnings.append("mps vram_gb exceeds system_ram_gb; unified-memory accounting is required")
    pressure = assess_workload(workload, rules, warnings)
    precision_support = hardware.get("precision_support", [])
    assessments: List[Dict[str, Any]] = []
    for candidate in data.get("candidates", []):
        prepared = dict(candidate)
        prepared["_precision_support"] = precision_support
        assessments.append(
            assess_candidate(prepared, pressure["level"], available_vram, rules, profile)
        )

    ranked = sorted(
        enumerate(assessments),
        key=lambda item: (
            VERDICT_RANK.get(item[1]["verdict"], 5),
            0 if data["candidates"][item[0]].get("installed") is True else 1,
            item[1]["vram_low_gb"] if item[1]["vram_low_gb"] is not None else 9999,
            item[0],
        ),
    )
    tiers = [item["fit_tier"] for item in assessments]
    fit_tier = "F2" if "F2" in tiers else "F1" if "F1" in tiers else "F0"
    return {
        "fit_tier": fit_tier,
        "fit_status_line": f"Fit estimate: {fit_tier} supplied-requirement" if fit_tier == "F2" else (
            f"Fit estimate: {fit_tier} heuristic-planning-band" if fit_tier == "F1" else "Fit estimate: F0 not assessed"
        ),
        "backend": backend,
        "hardware": {
            "gpu_name": hardware.get("gpu_name"),
            "vram_gb": hardware.get("vram_gb"),
            "available_vram_gb": available_vram,
            "system_ram_gb": hardware.get("system_ram_gb"),
            "peak_vram_gb": hardware.get("peak_vram_gb"),
            "backend_profile": profile,
            "backend_profile_source": profile_source,
            "evidence": hardware.get("evidence"),
            "source": hardware.get("source"),
        },
        "workload_pressure": pressure,
        "candidates": assessments,
        "ranking": [item[1]["id"] for item in ranked],
        "selection_basis": "VRAM fit only; speed and output quality are not assessed",
        "next_user_facts": next_user_facts(data, assessments, warnings, profile),
    }


def check_request(path: str, rules_path: Optional[str] = None) -> Dict[str, Any]:
    report: Dict[str, Any] = {
        "file": path,
        "status": "invalid",
        "fit_tier": "F0",
        "errors": [],
        "warnings": [],
        "assessment": None,
    }
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception as error:
        report["errors"].append(f"cannot read request: {error}")
        report["rendered"] = render_report(report)
        return report
    errors, warnings = validate_request(data)
    report["errors"].extend(errors)
    report["warnings"].extend(warnings)
    if errors:
        report["rendered"] = render_report(report)
        return report
    rules = load_rules(rules_path)
    report["assessment"] = assess_request(data, rules, report["warnings"])
    report["fit_tier"] = report["assessment"]["fit_tier"]
    report["status"] = "checked"
    report["rendered"] = render_report(report)
    return report


def render_report(report: Dict[str, Any]) -> str:
    lines = [
        f"Hardware fit status: {report['status']}",
        f"Fit tier: {report['fit_tier']}",
        f"Errors: {len(report['errors'])}",
        f"Warnings: {len(report['warnings'])}",
    ]
    assessment = report.get("assessment")
    if isinstance(assessment, dict):
        lines.append(assessment["fit_status_line"])
        backend = assessment.get("backend", {})
        if isinstance(backend, dict) and backend.get("profile"):
            lines.append(
                "Backend profile: {0} ({1}; {2})".format(
                    backend["profile"], backend.get("profile_source", "unknown"), backend.get("memory_model", "unknown")
                )
            )
        lines.append(
            "Available VRAM: {0} GB".format(assessment["hardware"]["available_vram_gb"])
        )
        lines.append(f"Workload pressure: {assessment['workload_pressure']['level']}")
        lines.append("Ranking: " + " > ".join(assessment["ranking"]))
        for candidate in assessment["candidates"]:
            low = candidate["vram_low_gb"]
            high = candidate["vram_high_gb"]
            band = "unknown" if low is None else f"{low:g}-{high:g} GB"
            lines.append(f"{candidate['id']}: {candidate['verdict']} [{band}] {candidate['fit_tier']}")
        lines.append(assessment["selection_basis"])
        if assessment["next_user_facts"]:
            lines.append("Next user facts:")
            lines.extend(f"- {fact}" for fact in assessment["next_user_facts"])
    if report["errors"]:
        lines.append("Errors:")
        lines.extend(f"- {error}" for error in report["errors"])
    if report["warnings"]:
        lines.append("Warnings:")
        lines.extend(f"- {warning}" for warning in report["warnings"])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Assess hardware fit and VRAM planning bands")
    sub = parser.add_subparsers(dest="command", required=True)
    template_parser = sub.add_parser("template")
    template_parser.add_argument("--out", required=True)
    check_parser = sub.add_parser("check")
    check_parser.add_argument("--file", required=True)
    check_parser.add_argument("--rules")
    check_parser.add_argument("--out")
    check_parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.command == "template":
        new_request(args.out)
        print(f"created {args.out}")
        return
    report = check_request(args.file, args.rules)
    rendered = json.dumps(report, indent=2, sort_keys=True) if args.json else render_report(report)
    if args.out:
        Path(args.out).write_text(rendered + "\n", encoding="utf-8")
        print(f"wrote {args.out}")
    else:
        print(rendered)
    if report["errors"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
