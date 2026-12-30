# UGC Validation Research

[Why UGC validation fails and how to fix it](VALIDATION_FAILURES.md)

[Allowed and blocked instance classes by asset type](INSTANCE_CLASSES.md) · [Studio attachment rules](instance_rules.json)

Research into Roblox Studio's UGC validation pipeline, combining the validation modules shipped with Studio and focused native decompilation in IDA Professional 9.5.

## Findings and evidence

[Read all 469 Luau files by folder](LUA_SOURCE.md) or jump to the [entry points](sources/UGCValidation/init.lua#L42) and [validation pipeline](sources/UGCValidation/validationSystem/ValidationManager.lua#L502).

- [Analysis report](ugc_validation_analysis.md): pipeline, check families, recovered native predicates, addresses, and coverage limits.
- [Module catalogue](ugc_validation_inventory.md): 103 general checks and 22 asset-quality consumers, linked to the preserved source.
- [Machine-readable inventory](ugc_validation_inventory.json): module metadata, data dependencies, native service references, diagnostic keys, and hashes.
- [Native IDA evidence](UGC_IDA): discovery results, registration decompilation, callbacks, predicates, and verified annotations.
- [Source snapshot](sources/UGCValidation): 491 files from the investigated Studio installation.
- [Source manifest](source_manifest.json) and [provenance](provenance.json): source hashes, executable identity, tooling versions, and artifact checksums.

The native analysis confirms five method registrations and follows four UGC service callbacks. Sixteen functions were decompiled; thirteen descriptive function names and comments were applied and verified. The recovered vertex-color predicate requires white RGB values and optionally opaque alpha. The triangle-area predicate rejects a squared cross-product magnitude equal to zero.

## Annotated IDA database

Download [Studio_UGC_IDA.zip](https://github.com/orazal12/UGC-Validation-Research/releases/download/v0.1.0/Studio_UGC_IDA.zip) from the [research snapshot release](https://github.com/orazal12/UGC-Validation-Research/releases/tag/v0.1.0). The archive contains `Studio_UGC.i64` and its SHA-256 checksum. The uncompressed database is 1,500,136,375 bytes; it is stored as a release asset rather than a Git object.

Use [SHA256SUMS.txt](SHA256SUMS.txt) to verify the archive and extracted database. Open the extracted database with IDA Professional 9.5. Analyst-assigned names use the `ugc_` prefix and are explained in the report.

## Reproduce the source inventory

Requires Python 3.9 or later; no external Python packages are needed for this inventory:

```powershell
python .\ugc_validation_inventory.py .\sources\UGCValidation .\ugc_validation_inventory.json
```

The script performs a static text inventory and writes JSON and an adjacent Markdown catalogue. It does not execute Luau. Regex-derived references can include comments; the report distinguishes inventory results from manually followed checks.

## Reproduce focused native collection

`ugc_ida_focused.py` and `ugc_ida_decompile.py` use the official IDA Nexus Python API. Run them in the Python environment used by the installed official IDA MCP server. This investigation used IDA 9.5 and `ida-nexus==0.15.0`.

```powershell
python .\ugc_ida_focused.py 'PATH\TO\Studio_UGC.i64' .\UGC_IDA\native_targets.json
python .\ugc_ida_decompile.py 'PATH\TO\Studio_UGC.i64' .\UGC_IDA\selected_functions.json 0x145F858A0 0x145F85750
```

These scripts open the database with whole-executable automatic analysis disabled. The decompilation script creates instruction/function definitions for explicitly selected functions and saves those analysis changes. It does not patch executable bytes.

## Coverage

The target is Studio file version `0, 751, 0, 7511608`, SHA-256 `AB41E558396AA81949342674B40FF0970E3E7EFCA62D81A6890BB3EEA87C4C42`. Addresses in the report use image base `0x140000000` and apply to this exact build.

The original whole-program analysis exceeded the MCP query timeout; the recorded native findings come from focused analysis. Cross-reference coverage is incomplete. Module counts describe files shipped with this build, not checks active for every upload. Effective runtime flags and numeric rules were not captured, and no asset upload or backend acceptance test was performed.

The source snapshot preserves Roblox's shipped validation code without changing its existing attribution or headers. No repository-wide license is applied to that third-party source.
