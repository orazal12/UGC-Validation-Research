"""Inventory shipped UGC validation source without importing or executing it."""
import argparse
import hashlib
import json
import re
from pathlib import Path

SERVICE_CALL = r"UGCValidationService\s*(?:::\s*any\s*\))?\s*:\s*([A-Za-z0-9_]+)"


def inventory(root: Path) -> dict:
    modules = []
    native_calls = {}
    for group in ("validationFolders", "assetQualityFolders"):
        for path in sorted((root / group).glob("*/*.lua")):
            text = path.read_text(encoding="utf-8-sig")
            if path.stem != path.parent.name:
                continue
            def members(field, enum):
                match = re.search(r"\." + field + r"\s*=\s*\{(.*?)\}", text, re.S)
                return sorted(set(re.findall(r"ValidationEnums\." + enum + r"\.([A-Za-z0-9_]+)", match[1]))) if match else []
            calls = sorted(set(re.findall(SERVICE_CALL, text)))
            modules.append({
                "module": path.stem, "group": group,
                "path": str(path.relative_to(root)),
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "categories": members("categories", "UploadCategory"),
                "required_data": members("requiredData", "SharedDataMember"),
                "conditional_data": members("conditionalData", "SharedDataMember"),
                "prerequisite_tests": members("prereqTests", "ValidationModule"),
                "native_calls": calls,
                "diagnostic_keys": sorted(set(re.findall(r"ErrorSourceStrings\.Keys\.([A-Za-z0-9_]+)", text))),
            })
    for path in sorted(root.rglob("*.lua")):
        for n, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
            for name in re.findall(SERVICE_CALL, line):
                native_calls.setdefault(name, []).append({"path": str(path.relative_to(root)), "line": n})
    return {
        "source_root": str(root),
        "method": "Static regex inventory; comments can contain calls. No Luau execution, flag evaluation, or complete parser resolution.",
        "module_count": len(modules),
        "general_module_count": sum(m["group"] == "validationFolders" for m in modules),
        "asset_quality_module_count": sum(m["group"] == "assetQualityFolders" for m in modules),
        "modules": modules,
        "native_service_references": native_calls,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if not (args.root / "validationSystem" / "ValidationManager.lua").is_file():
        parser.error("root does not contain validationSystem/ValidationManager.lua")
    result = inventory(args.root)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    lines = ["# Shipped UGC validation module catalogue", "",
             f"Source root: `{args.root}`", "", result["method"], "",
             "Counts describe files shipped in this build, not tests enabled for a particular upload.", "",
             "An empty category extraction may mean an expression defines categories. Calls listed here are direct textual references; helper calls and other services are not expanded.", ""]
    for group in ("validationFolders", "assetQualityFolders"):
        lines += [f"## {group}", "", "| Module | Categories extracted | Direct UGCValidationService references |", "|---|---|---|"]
        for item in result["modules"]:
            if item["group"] == group:
                path = args.root / item["path"]
                label = f"[{item['module']}](<{path}>)"
                lines.append(f"| {label} | {', '.join(item['categories']) or 'Expression / none extracted'} | {', '.join(item['native_calls']) or 'None extracted'} |")
        lines.append("")
    args.output.with_suffix(".md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("module_count", "general_module_count", "asset_quality_module_count")}))
    print("Native service reference names:", len(result["native_service_references"]))


if __name__ == "__main__":
    main()
