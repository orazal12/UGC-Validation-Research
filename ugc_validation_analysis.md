# Roblox Studio UGC validation analysis

## Scope and target identity

This investigation maps the shipped UGC validation pipeline, its checks, and the boundary between Luau orchestration, native geometry/image services, and externally supplied asset-quality results.

- Executable: `RobloxStudioBeta.exe`
- File version: `0, 751, 0, 7511608`
- File size: 247,120,848 bytes
- SHA-256: `AB41E558396AA81949342674B40FF0970E3E7EFCA62D81A6890BB3EEA87C4C42`
- Analysis engine: IDA Professional 9.5, through the official Hex-Rays MCP, headless `idat` backend.
- Shipped source root: `ExtraContent\LuaPackages\Packages\_Index\UGCValidation\UGCValidation`, relative to the executable's directory.

The source inventory finds **103 general validation modules and 22 asset-quality modules**. These are shipped module counts, not a claim that all 125 run for every asset. Upload category, feature availability, dependencies, and the consumer environment select the applicable checks.

The native pass confirmed five method registrations, followed four UGC service callbacks, and decompiled the vertex-color and triangle-area predicates. The focused [IDA database archive](https://github.com/orazal12/UGC-Validation-Research/releases/download/v0.1.0/Studio_UGC_IDA.zip) includes 13 verified analyst-assigned function names and comments. These labels are descriptive findings, not recovered debug symbols.

The [complete catalogue](ugc_validation_inventory.md) links each module to the preserved source snapshot. The [JSON inventory](ugc_validation_inventory.json) includes source hashes, extracted categories, data requirements, prerequisite checks, service references, and diagnostic keys. Its regular-expression extraction is an index, not a complete Luau parser or proof of runtime execution.

[Browse all 469 Luau source files](LUA_SOURCE.md), including the helpers and rule definitions used by these checks.

## Pipeline

[`init.lua`](sources/UGCValidation/init.lua) exports `ValidateAsset` and `ValidateFinalizedBundle` from [`validationSystem/ValidationManager.lua`](sources/UGCValidation/validationSystem/ValidationManager.lua). Legacy entry points remain present and route through [`validation/validateInternal.lua`](sources/UGCValidation/validation/validateInternal.lua) and specialized accessory/body validators. This build therefore contains both a newer modular framework and legacy validation paths; the presence of a module does not establish which path a particular Studio action uses.

```mermaid
flowchart TD
    A[Asset or finalized bundle] --> B[Choose upload category and applicable checks]
    B --> C[Validate expected root schema]
    C --> D[Fetch requested meshes, images, cages and metadata]
    D --> E[Run checks in prerequisite layers]
    D --> F[Fetch asset-quality summaries when requested]
    F --> E
    E --> G[Aggregate states, failures, warnings and diagnostic strings]
```

[`ValidationModuleLoader.lua`](sources/UGCValidation/validationSystem/ValidationModuleLoader.lua) loads general modules from `validationFolders/` and quality modules from `assetQualityFolders/`. Modules declare categories, required and conditional data, prerequisite tests, a run function, and optional feature/shadow gates. Quality modules additionally receive required asset-quality data.

[`ValidationManager.lua`](sources/UGCValidation/validationSystem/ValidationManager.lua) selects the applicable checks, constructs their prerequisite graph, and first runs [`ExpectedRootSchema`](sources/UGCValidation/validationFolders/ExpectedRootSchema/ExpectedRootSchema.lua). A schema failure returns results before the remaining checks. It fetches the requested shared data and schedules tests in layers. Asset-quality tests wait for their fetched summary. The result includes `pass`, `states`, `numFailures`, `numWarnings`, `failureMap`, `warningMap`, `relevantSourceStrings`, `ranIntoInternalError`, and an asset-quality job identifier.

[`ValidationTestWrapper.lua`](sources/UGCValidation/validationSystem/ValidationTestWrapper.lua) verifies prerequisite success and required data, handles quality-service error summaries, invokes a module under `pcall`, and completes its reporter. The states distinguish `PASS`, `FAIL`, `ERROR`, `TIMEOUT`, and `CANNOT_START`. Warnings and failed checks are separate concepts. For example, the shipped manifold quality consumer emits warnings rather than directly failing validation.

Evidence: [`init.lua:42`](sources/UGCValidation/init.lua#L42), [`validationSystem/ValidationModuleLoader.lua:72`](sources/UGCValidation/validationSystem/ValidationModuleLoader.lua#L72), [`validationSystem/ValidationManager.lua:96`](sources/UGCValidation/validationSystem/ValidationManager.lua#L96), [`validationSystem/ValidationManager.lua:396`](sources/UGCValidation/validationSystem/ValidationManager.lua#L396), [`validationSystem/ValidationManager.lua:502`](sources/UGCValidation/validationSystem/ValidationManager.lua#L502), and [`validationSystem/ValidationTestWrapper.lua:78`](sources/UGCValidation/validationSystem/ValidationTestWrapper.lua#L78).

## Confirmed check families

| Family | Representative shipped modules | What the source establishes |
|---|---|---|
| Root and instance schema | [`ExpectedRootSchema`](sources/UGCValidation/validationFolders/ExpectedRootSchema/ExpectedRootSchema.lua), [`SingleInstanceSelected`](sources/UGCValidation/validationFolders/SingleInstanceSelected/SingleInstanceSelected.lua), [`InstanceTreeMatchesSchema`](sources/UGCValidation/validationFolders/InstanceTreeMatchesSchema/InstanceTreeMatchesSchema.lua), [`PropertyRequirementsValid`](sources/UGCValidation/validationFolders/PropertyRequirementsValid/PropertyRequirementsValid.lua) | Checks selection/root shape, allowed instance organization, and required properties. |
| Content dependencies | [`DescendantIdsAllowed`](sources/UGCValidation/validationFolders/DescendantIdsAllowed/DescendantIdsAllowed.lua), [`DescendantIdsNotMissing`](sources/UGCValidation/validationFolders/DescendantIdsNotMissing/DescendantIdsNotMissing.lua), [`DescendantIdsPublished`](sources/UGCValidation/validationFolders/DescendantIdsPublished/DescendantIdsPublished.lua), [`ContentNotEditable`](sources/UGCValidation/validationFolders/ContentNotEditable/ContentNotEditable.lua) | Validates referenced content and publication/editability constraints. |
| Geometry budgets | [`TriangleCountBounded`](sources/UGCValidation/validationFolders/TriangleCountBounded/TriangleCountBounded.lua), [`TriangleAreaValid`](sources/UGCValidation/validationFolders/TriangleAreaValid/TriangleAreaValid.lua), [`VertexDensityBounded`](sources/UGCValidation/validationFolders/VertexDensityBounded/VertexDensityBounded.lua), [`SurfaceAreaBounded`](sources/UGCValidation/validationFolders/SurfaceAreaBounded/SurfaceAreaBounded.lua) | Combines native mesh measurements with category-specific acceptance logic. |
| Dimensions and placement | [`MeshBoundsValid`](sources/UGCValidation/validationFolders/MeshBoundsValid/MeshBoundsValid.lua), [`AssetBoundsValid`](sources/UGCValidation/validationFolders/AssetBoundsValid/AssetBoundsValid.lua), [`MeshSizePropertyCorrect`](sources/UGCValidation/validationFolders/MeshSizePropertyCorrect/MeshSizePropertyCorrect.lua), [`IndividualMeshPartBoundsValid`](sources/UGCValidation/validationFolders/IndividualMeshPartBoundsValid/IndividualMeshPartBoundsValid.lua), [`AttachmentBoundsValid`](sources/UGCValidation/validationFolders/AttachmentBoundsValid/AttachmentBoundsValid.lua) | Checks mesh and declared dimensions, placement, and attachment bounds. |
| Mesh appearance | [`VertexColorsOpaque`](sources/UGCValidation/validationFolders/VertexColorsOpaque/VertexColorsOpaque.lua), [`AssetOpacityValid`](sources/UGCValidation/validationFolders/AssetOpacityValid/AssetOpacityValid.lua), [`SurfaceAppearanceOpacityValid`](sources/UGCValidation/validationFolders/SurfaceAppearanceOpacityValid/SurfaceAppearanceOpacityValid.lua), [`MaterialsAllowed`](sources/UGCValidation/validationFolders/MaterialsAllowed/MaterialsAllowed.lua) | Applies vertex-color, transparency, material, and appearance rules. |
| Texture budgets | [`TextureSizeBounded`](sources/UGCValidation/validationFolders/TextureSizeBounded/TextureSizeBounded.lua), [`SurfaceAppearanceTexturesBounded`](sources/UGCValidation/validationFolders/SurfaceAppearanceTexturesBounded/SurfaceAppearanceTexturesBounded.lua), [`TexturePackConsistent`](sources/UGCValidation/validationFolders/TexturePackConsistent/TexturePackConsistent.lua) | Checks image dimensions and texture/map consistency. |
| Cages and layering | [`CageUVValuesCorrect`](sources/UGCValidation/validationFolders/CageUVValuesCorrect/CageUVValuesCorrect.lua), [`CageUVNoDuplicates`](sources/UGCValidation/validationFolders/CageUVNoDuplicates/CageUVNoDuplicates.lua), [`CageMeshDistanceBounded`](sources/UGCValidation/validationFolders/CageMeshDistanceBounded/CageMeshDistanceBounded.lua), [`LCWithinRenderBounds`](sources/UGCValidation/validationFolders/LCWithinRenderBounds/LCWithinRenderBounds.lua), [`VerticesNotCoincident`](sources/UGCValidation/validationFolders/VerticesNotCoincident/VerticesNotCoincident.lua) | Checks cage reference UVs, duplicate coordinates, spatial relationships, and coincident vertices. |
| Rig and dynamic heads | [`BodySkinnedToSchema`](sources/UGCValidation/validationFolders/BodySkinnedToSchema/BodySkinnedToSchema.lua), [`LCSkinnedToSchema`](sources/UGCValidation/validationFolders/LCSkinnedToSchema/LCSkinnedToSchema.lua), [`DynamicHeadFacsPresent`](sources/UGCValidation/validationFolders/DynamicHeadFacsPresent/DynamicHeadFacsPresent.lua), [`DynamicHeadControlsActive`](sources/UGCValidation/validationFolders/DynamicHeadControlsActive/DynamicHeadControlsActive.lua), [`FacsJointBoundsValid`](sources/UGCValidation/validationFolders/FacsJointBoundsValid/FacsJointBoundsValid.lua) | Checks skinning schema and facial animation/control data. |
| Animations | The `CurveAnim*` modules, [`AnimationWeightPositive`](sources/UGCValidation/validationFolders/AnimationWeightPositive/AnimationWeightPositive.lua), [`AnimationPackNoDuplicateIds`](sources/UGCValidation/validationFolders/AnimationPackNoDuplicateIds/AnimationPackNoDuplicateIds.lua) | Checks animation schemas, numerical data, duration/speed/bounds, and joint/bone relationships. |
| Serialized payload budget | [`SerializedAssetSizeBounded`](sources/UGCValidation/validationFolders/SerializedAssetSizeBounded/SerializedAssetSizeBounded.lua) | Measures serialized asset size against a category-specific maximum in its applicable consumer context. |
| Asset quality | 22 `Measure_*` consumer modules | Interprets externally obtained quality summaries for manifoldness, watertightness, intersections, UV bounds, texture metrics, cages, and other measurements. |

## Specific predicates recovered from shipped source

### Triangle counts

[`validationFolders/TriangleCountBounded/TriangleCountBounded.lua`](sources/UGCValidation/validationFolders/TriangleCountBounded/TriangleCountBounded.lua) calls `UGCValidationService:GetEditableMeshTriCount`.

- Accessories: each render mesh fails when its triangle count exceeds `Constants.MAX_HAT_TRIANGLES`.
- Torso/limbs and dynamic heads: render-mesh counts are summed for the asset type. Failure occurs above the configured per-type maximum plus its percentage tolerance.
- The diagnostic keys distinguish a per-mesh overrun (`MeshGeometry_TriangleCountExceeded`) from a total budget overrun (`MeshGeometry_TotalTriangleCountExceeded`).

The comparison and aggregation are visible in Luau; the native method provides the measurement.

### Texture dimensions

[`validationFolders/TextureSizeBounded/TextureSizeBounded.lua`](sources/UGCValidation/validationFolders/TextureSizeBounded/TextureSizeBounded.lua) reads image dimensions through `UGCValidationService:GetEditableImageSize`. It fails when **either** width or height exceeds the selected maximum. Loading failures produce a separate diagnostic.

`ConstantsInterface.getTextureLimit` resolves limits by asset type and texture property, with a general fallback. It distinguishes maps such as ColorMap, MetalnessMap, NormalMap, and RoughnessMap. Body-part PBR maps and non-PBR direct textures are handled in this module; accessory SurfaceAppearance budgets have a separate validator.

### Vertex colors

[`validationFolders/VertexColorsOpaque/VertexColorsOpaque.lua`](sources/UGCValidation/validationFolders/VertexColorsOpaque/VertexColorsOpaque.lua) calls `ValidateEditableMeshVertColors(editableMesh, checkTransparency)` for every render mesh. The transparency argument is enabled for torso/limbs and dynamic heads. The source's documented intent is white vertex colors, with an additional transparency requirement for those body categories. A false result emits `VertexColors_NotOpaque`.

### Degenerate triangles and coplanar intersections

[`TriangleAreaValid`](sources/UGCValidation/validationFolders/TriangleAreaValid/TriangleAreaValid.lua) invokes `ValidateEditableMeshTriangleArea` on render meshes and available outer cages. A false result maps to `MeshGeometry_ZeroAreaTriangle`.

[`NoCoplanarTriangles`](sources/UGCValidation/validationFolders/NoCoplanarTriangles/NoCoplanarTriangles.lua) computes an allowed intersection count as the floor of a configured percentage of triangle count, then invokes `IsEditableMeshNumCoplanarIntersectionsOverLimit` with the editable mesh and its scale. This describes the caller's interpretation; it does not by itself recover the native intersection algorithm or numerical tolerances.

### Cage UVs and coincident vertices

[`CageUVNoDuplicates`](sources/UGCValidation/validationFolders/CageUVNoDuplicates/CageUVNoDuplicates.lua) combines the shipped reference UV values and calls `ValidateEditableMeshUVDuplicates` for inner and outer cages. It compares the returned count against a configured duplicate threshold.

[`VerticesNotCoincident`](sources/UGCValidation/validationFolders/VerticesNotCoincident/VerticesNotCoincident.lua) calls `GetEditableMeshVerticesSimilarityRate` with unit scale. It floors the returned ratio multiplied by 100 and compares that percentage with a configured maximum. The distance metric behind the ratio is native and cannot be inferred solely from this caller.

## Where limits originate

Many important limits are **not hard-coded numeric constants in these validators**.

[`util/ValidationRulesUtil.lua:36`](sources/UGCValidation/util/ValidationRulesUtil.lua#L36) caches `AvatarCreationService:GetValidationRules()`. [`Constants.lua:29`](sources/UGCValidation/Constants.lua#L29) obtains `MeshRules.AccessoryMaxTriangles`; [`Constants.lua:31`](sources/UGCValidation/Constants.lua#L31) obtains `TextureRules.MaxTextureSize`; the body-part triangle map at [`Constants.lua:579`](sources/UGCValidation/Constants.lua#L579) uses `MeshRules.BodyPartMaxTriangles` by asset type. [`ConstantsInterface.lua:70`](sources/UGCValidation/ConstantsInterface.lua#L70) resolves per-map texture limits from the same rules object.

Consequently, this static investigation establishes the field names and comparisons, but does not claim a live value for those rule fields. It also does not treat a flag's source default as proof of its effective value in a running Studio or backend job.

## Native IDA findings

Addresses below are virtual addresses at image base `0x140000000`, tied to the executable hash above. They are not runtime addresses for an arbitrary Studio build.

| Registered method | Registration function | Registered native callback | Followed implementation |
|---|---|---|---|
| `GetEditableMeshTriCount` | `0x140359270` | `0x144C6C510` | Count accessors at `0x145976D20` and `0x145976DE0` |
| `ValidateEditableMeshVertColors` | `0x14035D7D0` | `0x144C78D20` | Color predicate at `0x145F858A0` |
| `ValidateEditableMeshTriangleArea` | `0x14035CF60` | `0x144C787D0` | Area predicate at `0x145F85750` |
| `IsEditableMeshNumCoplanarIntersectionsOverLimit` | `0x14035B0A0` | `0x144C716D0` | Delegation through `0x145F92410`; full intersection algorithm not characterized |
| `GetValidationRules` | `0x14043F470` | `0x145E552C0` | Rules-container builder at `0x146193F80` |

The initial cross-reference candidates were discovered by scanning IDA-loaded segments for method strings and RIP-relative LEA candidates. Raw instruction-byte patterns alone do not prove instruction boundaries. The five registration functions were then decoded and decompiled, confirming the method strings, assigned callback pointers, and argument registration. This confirmation is stronger than the initial pattern scan.

### Vertex colors: exact recovered predicate

The registration explicitly names `editableMesh` and `includeAlpha`. Its native callback rejects a missing EditableMesh, fetches mesh data, and delegates to the color predicate.

The predicate iterates records with a 40-byte stride. The three inspected color-channel bytes must each equal `0xFF`. When `includeAlpha` is enabled, the fourth inspected byte must also equal `0xFF`. It returns false on the first mismatch and true after examining every record. An empty range returns true at this primitive level; selection/schema validity is handled elsewhere in the pipeline.

This confirms the Luau module's white-color intent and its distinction between body transparency checks and accessory color checks. The record layout is inferred from accesses in this function; no complete mesh structure type was recovered.

### Triangle area: exact recovered predicate

The native wrapper fetches mesh data and calls `0x145F85750`. That predicate traverses triangle indices and reads vertex positions. For each triangle it forms two edge vectors and computes the squared length of their cross product. The decompiled rejection comparison is against `0.0f`.

No explicit epsilon threshold is visible in this function. This establishes the predicate's comparison; it is not a claim of robust exact arithmetic, nor a statement about every numerical-sanity check elsewhere. The primitive returns true when there are no triangles, with higher-level geometry/schema checks remaining separate.

### Triangle count: measurement, not budget enforcement

The callback rejects a missing EditableMesh and selects a count-accessor path based on an internal feature value. One recovered accessor computes a stored counter plus twice another stored counter; another can return only the first counter. The semantic identities of those two internal counters were not established in this pass.

The budget comparison is clearly visible in the shipped Luau [`TriangleCountBounded`](sources/UGCValidation/validationFolders/TriangleCountBounded/TriangleCountBounded.lua) module. The recovered native callback does not itself contain the accessory maximum or the body-part tolerance comparison. This distinction prevents mistaking a measurement accessor for the entire validation rule.

### Coplanar intersections and validation rules

The native registration confirms the coplanar method's arguments: `editableMesh`, `limit`, `meshScale`, and `intersectBackFaces`. The callback fetches mesh data, constructs a scale-aware callable, obtains a triangle count, and passes the limit/count/callable/back-face setting into the next helper. The deeper intersection algorithm and geometric tolerances were not fully recovered.

`GetValidationRules` resolves through a small thunk to a return-container builder that invokes six helper builders. This corroborates the Luau rules-provider boundary. This pass did not decode all builder fields or establish effective runtime numeric limits.

### Native evidence files

- [Native target discovery](UGC_IDA/native_targets.json): segment layout, exact method-string locations, and candidate references.
- [Registration decompilation](UGC_IDA/registration_decompilation.json): five method registrations and their callback assignments.
- [Native service callbacks](UGC_IDA/native_methods.json): argument/data checks and delegation for four UGC methods.
- [Native predicates and count accessors](UGC_IDA/native_primitives.json): recovered color, area, count and rules-thunk routines.
- [Rules and intersection delegation](UGC_IDA/rules_and_intersections.json): the next rules/container and intersection helpers.
- [Verified annotations](UGC_IDA/annotations.json): thirteen applied and read-back-verified analyst names and comments.

The JSON files preserve IDA stdout, stderr, and result envelopes. Pseudocode contains inferred types and decompiler-generated names; it is not original C++ source.

## Verification and limits

The initial whole-executable Python query exceeded the MCP client's 300-second tool-call timeout while waiting on autoanalysis. An attempted early query also timed out. A separate focused database was then created with automatic whole-executable analysis disabled. Relevant function bodies were decoded and decompiled individually. Whole-program cross-reference coverage is therefore incomplete.

The original analysis worker was subsequently closed through the official MCP tool, which reported its final lease released and its database saved. The focused database was saved separately. No executable bytes were patched, and no live Studio session was instrumented.

The source inventory ran successfully and emitted 125 module records. All five selected registration decompilations, four selected native callbacks, five primitive/accessor/thunk decompilations, and two further helper decompilations returned pseudocode without reported stderr. Thirteen function names and comments were applied and verified by reading them back.

No test asset was supplied, no asset was uploaded, and no server-side acceptance result was observed. Effective feature settings, complete native algorithms behind every module, and live numeric rules remain outside the verified results.

## Local checks versus asset-quality computation

`ValidationManager.fetchQualityResults` obtains a quality summary through `AssetQualityService`. Depending on supplied context, the code can work from a generated scene/glTF, a job ID, or a summary URL. It decodes returned JSON into `aqsSummaryData`, tracks fetch status and retries, and then permits the quality consumer modules to run.

The shipped [`Measure_Mesh_Manifold`](sources/UGCValidation/assetQualityFolders/Measure_Mesh_Manifold/Measure_Mesh_Manifold.lua) module, for example, consumes a summary score and emits a warning when a part's score differs from 100. This is evidence about the **consumer**, not recovery of the quality service's mesh-analysis implementation.

The source distinguishes Studio, backend, and in-experience consumer environments. No upload was performed in this investigation, and no backend acceptance or enforcement behavior was exercised. Passing an inspected local predicate is not evidence that an asset will be accepted by publication services.

## Reproduce the source inventory

Run the included `ugc_validation_inventory.py` with a Python interpreter, the shipped UGCValidation directory, and an output JSON path:

```powershell
python .\ugc_validation_inventory.py .\sources\UGCValidation .\ugc_validation_inventory.json
```

The script writes JSON and an adjacent Markdown catalogue. It reads source files without importing or executing Luau. Source hashes support subsequent comparison with another Studio build.
