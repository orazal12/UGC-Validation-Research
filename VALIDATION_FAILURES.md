# Why UGC validation fails

Start with the first error in Studio. If the root check fails, Studio can stop before checking the mesh or textures. Fix the hierarchy first and run validation again.

## Which classes can block upload?

**`Script`, `LocalScript`, `ModuleScript`, `ParticleEmitter`, `Fire`, `Smoke` and `Sparkles`** are explicitly banned descendants in the tree check for rigid accessories, layered clothing, eyebrows, eyelashes, makeup and emotes. The check uses `IsA` throughout the subtree. Renaming an object or disabling a script leaves its class unchanged. Remove these objects from the upload copy.

**Any extra instance can fail the schema.** At each checked position, every direct child must match a slot by exact class and, where specified, name. Each required slot takes one child. Each optional slot takes at most one. A leaf accepts no children. See the [per-type tables](INSTANCE_CLASSES.md) for the exact slots and separately checked subtrees.

For example, this is a minimal rigid hat hierarchy. Each line shows the name followed by the class in parentheses.

```text
MyHat (Accessory)
└── Handle (MeshPart)
    └── HatAttachment (Attachment)
```

| Change in Explorer | Why it fails | Fix |
| --- | --- | --- |
| Add a `PointLight` or `Folder` under `Handle` | Neither has a slot there | Move it outside the submitted asset |
| Put `HatAttachment` directly under `MyHat` | The handle is missing its attachment and the accessory has an extra child | Move the attachment under `Handle` |
| Duplicate `HatAttachment` | The first attachment consumes the slot | Keep one correctly positioned attachment |
| Rename `Handle` to `HatMesh` | The required name no longer matches | Restore `Handle` |
| Replace the mesh part with a plain `Part` | The classic handle layout also needs a `SpecialMesh` | Include the mesh and attachment under the part or use the mesh part layout |

A separate name check can reject reserved character names such as `Head`, `HumanoidRootPart`, `Humanoid`, `Animate` and `Health` where that check applies. Check the asset category before renaming anything. A dynamic head actually requires `Head`.

## Match the error to the repair

| Studio error | What to inspect |
| --- | --- |
| `AssetSchemaWrongRootClass` or `AssetSchemaWrongRootName` | Select the expected top-level object for the chosen type. Check spelling and case. |
| `AssetSchemaMissingItem` | Look for a missing or misplaced child, a wrong class or a misspelled name. |
| `AssetSchemaUnexpectedItems` | Check the reported parent for leftovers, duplicate children and objects intended for a different parent. |
| `InstanceTreeBannedClass` or `InstanceTreeBannedName` | Expand nested objects. Check classes against the list above and names against the category rules. |
| `InstanceTagsFound` or `NoAttributes` | Remove tags or custom attributes from the flagged instances in the upload copy. |

### Common mistakes by asset type

- **Layered clothing, brows and lashes** need a `MeshPart` named `Handle` with an appropriate attachment and a `WrapLayer`. A rigid hat layout lacks the layer.
- **Makeup** uses a `Decal` with a `WrapTextureTransfer` named `WrapTextureTransfer`. Check that you selected the decal.
- **Thumbnails** can cause failure even when the mesh is correct. For regular accessories, an optional `ThumbnailConfiguration` of class `Configuration` needs `ThumbnailCameraTarget` (`ObjectValue`) and `ThumbnailCameraValue` (`CFrameValue`). Brows, lashes and makeup use `SkinColorValue` (`Color3Value`) in their thumbnail configuration instead.
- **Dynamic heads** need a `MeshPart` named `Head`. Check its `FaceControls`, `AvatarPartScaleType` string value, `WrapTarget` and required attachments.
- **Torso and limbs** require the correct named mesh parts in their folders. For `FolderStructureMismatch`, check the required `R15ArtistIntent` and `R15Fixed` folders and the empty `R6` folder when that layout is enforced.
- **Animations and emotes** use different roots. Check the `R15Anim` folder and named `StringValue` slots for animation sets. An emote uses an `Animation` root with only the specified optional `NumberValue` children.

## When the hierarchy looks correct

| Error or symptom | What to fix |
| --- | --- |
| `MeshGeometry_TriangleCountExceeded` | Reduce triangles on the flagged accessory mesh. |
| `MeshGeometry_TotalTriangleCountExceeded` | Check the combined triangle count across the body part. Reducing one small mesh may be insufficient. |
| `MeshGeometry_ZeroAreaTriangle` or `CoplanarTri_TooMany` | Remove collapsed triangles and inspect overlapping faces on the same plane. |
| `MeshGeometry_ExceedsBounds` or `MeshGeometry_NotCentered` | Check scale, placement and stray vertices against the selected category's bounds. |
| `MeshGeometry_VertexDensityExceeded` or `MeshGeometry_SurfaceAreaExceeded` | Simplify dense regions or remove unnecessary internal surfaces. |
| `VertexColors_NotOpaque` | For affected body and head meshes, export white vertex colors with full alpha (RGBA 255, 255, 255, 255). |
| `TextureSize_TooBig` | Check both width and height against the limit for that map. |
| `TextureSize_FailedToLoad` | Verify the texture reference and access, then retry loading before resizing. |
| `CageUV_IncorrectUVCount`, `CageUV_InvalidUVValue` or `CageUV_ExtraDuplicateUVs` | Compare the cage UVs with the matching template. Restore the expected count and layout and remove extra duplicates. |

Other checks cover referenced asset availability and permissions, skinning, facial controls, material opacity and animation timing, speed and rotation. Use the specific error and asset type to choose the next repair.

**A warning alone does not fail validation.** An enforced check can also fail to finish because of a load error, timeout or failed prerequisite. For `CANNOT_START`, resolve the earlier failure first. Retry after the dependencies load.

## Evidence and scope

Based on Studio **0.751.0.7511608** and the [captured rules](instance_rules.json). Active checks and limits may vary by build and publication settings. This guide summarizes source review. No live upload was tested, and passing these checks does not guarantee publication.

- [Class constants](sources/UGCValidation/Constants.lua) and [descendant checks](sources/UGCValidation/validationFolders/InstanceTreeMatchesSchema/InstanceTreeMatchesSchema.lua)
- [Schema definitions](sources/UGCValidation/util/CreateExpectedSchema.lua) and [tree matching](sources/UGCValidation/util/validateInstanceTreeAgainstSchema.lua)
- [Error messages](sources/UGCValidation/validationSystem/ErrorSourceStrings.lua) and [validation order](sources/UGCValidation/validationSystem/ValidationManager.lua)
