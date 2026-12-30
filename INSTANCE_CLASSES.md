# UGC instance class reference

Studio **0.751.0.7511608** · 36 individual asset types · 3 bundle categories

This covers the modular avatar validation package in this repository. The [Studio capture](instance_rules.json) records the accessory and body fields read from [AvatarCreationService.GetValidationRules](https://create.roblox.com/docs/reference/engine/classes/AvatarCreationService#GetValidationRules) and the layered category IDs read in Edit mode. The [asset enum](https://create.roblox.com/docs/reference/engine/enums/AssetType) supplies the numeric IDs. No upload was attempted. Live publication settings and legacy validation paths may differ.

## How to read the tables

**Every unlisted class or extra instance at a checked position is rejected.** This complement rule covers even classes absent from the explicit ban list. A slot consumes one direct child with the exact ClassName and, where specified, the exact name. Required slots occur once. Optional slots occur zero or one time. A list of names for one slot means choose one. Unnamed slots accept any name subject to other checks. A leaf takes no children. Separately validated subtrees are marked below.

The [root check](sources/UGCValidation/validationFolders/ExpectedRootSchema/ExpectedRootSchema.lua) uses the [schema generator](sources/UGCValidation/util/CreateExpectedSchema.lua) and [matcher](sources/UGCValidation/util/validateInstanceTreeAgainstSchema.lua). A wrong root produces AssetSchemaWrongRootClass or AssetSchemaWrongRootName. Missing children produce AssetSchemaMissingItem. Unmatched descendants produce AssetSchemaUnexpectedItems. A misplaced required child can produce both. [ValidationManager](sources/UGCValidation/validationSystem/ValidationManager.lua#L548) stops after a failed root check.

### Explicit descendant bans

For rigid accessories, layered clothing, brows/lashes, makeup and emotes, [InstanceTreeMatchesSchema](sources/UGCValidation/validationFolders/InstanceTreeMatchesSchema/InstanceTreeMatchesSchema.lua) checks descendants with IsA against **Script, LocalScript, ModuleScript, ParticleEmitter, Fire, Smoke, Sparkles**. This is an independent failure when the module runs. The earlier schema check may report the same object as unexpected first.

In those categories both root and descendant names are checked against [R6 and R15 body names](sources/UGCValidation/Constants.lua#L47) plus [reserved names](sources/UGCValidation/Constants.lua#L209) including Head, HumanoidRootPart, Humanoid, Body Colors, Shirt Graphic, Shirt, Pants, Health and Animate. The name rule is category-specific. Dynamic heads actually require the name Head.

## Accessories

All rows require an **Accessory** root and one direct child named **Handle**. Choose the matching layout below. The listed attachment is a required direct child of Handle. The [router](sources/UGCValidation/util/getUploadCategory.lua) checks layered IDs before rigid eligibility. Brows and lashes use their special schema even when grouped with layered clothing. The mapping reflects the observed Studio configuration.

| AssetType | ID | Layout | Attachment name, choose one |
|---|---:|---|---|
| Hat | 8 | Rigid | HatAttachment |
| HairAccessory | 41 | Rigid | HairAttachment |
| FaceAccessory | 42 | Rigid | FaceCenterAttachment or FaceFrontAttachment |
| NeckAccessory | 43 | Rigid | NeckAttachment |
| ShoulderAccessory | 44 | Rigid | LeftCollarAttachment or LeftShoulderAttachment or NeckAttachment or RightCollarAttachment or RightShoulderAttachment |
| FrontAccessory | 45 | Rigid | BodyFrontAttachment |
| BackAccessory | 46 | Rigid | BodyBackAttachment |
| WaistAccessory | 47 | Rigid | WaistBackAttachment or WaistCenterAttachment or WaistFrontAttachment |
| TShirtAccessory | 64 | Layered | BodyFrontAttachment |
| ShirtAccessory | 65 | Layered | BodyFrontAttachment |
| PantsAccessory | 66 | Layered | WaistCenterAttachment |
| JacketAccessory | 67 | Layered | BodyFrontAttachment |
| SweaterAccessory | 68 | Layered | BodyFrontAttachment |
| ShortsAccessory | 69 | Layered | WaistCenterAttachment |
| LeftShoeAccessory | 70 | Layered | LeftFootAttachment |
| RightShoeAccessory | 71 | Layered | RightFootAttachment |
| DressSkirtAccessory | 72 | Layered | WaistCenterAttachment |
| EyebrowAccessory | 76 | Brow/lash | FaceCenterAttachment or FaceFrontAttachment |
| EyelashAccessory | 77 | Brow/lash | FaceCenterAttachment or FaceFrontAttachment |

| Layout and source | Required Handle and children | Optional Handle children | Blocked examples |
|---|---|---|---|
| [Rigid mesh](sources/UGCValidation/util/createMeshPartAccessorySchema.lua) | MeshPart with Attachment | SurfaceAppearance named SurfaceAppearance, StringValue named AvatarPartScaleType, TouchTransmitter named TouchInterest | SpecialMesh, WrapLayer |
| [Rigid classic](sources/UGCValidation/util/createAccessorySchema.lua) | Part with Attachment and SpecialMesh | StringValue named AvatarPartScaleType, TouchTransmitter | SurfaceAppearance, WrapLayer |
| [Layered](sources/UGCValidation/util/createLayeredClothingSchema.lua) | MeshPart with Attachment and WrapLayer | SurfaceAppearance, StringValue named AvatarPartScaleType, TouchTransmitter | SpecialMesh, WrapTarget |
| [Brow/lash](sources/UGCValidation/util/createEyebrowEyelashSchema.lua) | MeshPart with Attachment and WrapLayer | SurfaceAppearance, StringValue named AvatarPartScaleType, TouchTransmitter | SpecialMesh, WrapTarget |

The rigid generator selects the mesh layout when a direct MeshPart exists. Two handles, a second Attachment, or a Folder grouping the Handle children fail the structural check.

**Optional thumbnail slot** under Accessory only. Configuration named ThumbnailConfiguration, containing both ObjectValue named ThumbnailCameraTarget and CFrameValue named ThumbnailCameraValue for rigid and layered layouts. Brows and lashes instead require one Color3Value named SkinColorValue inside that configuration. An empty configuration fails in either layout.

## Makeup

| AssetType | Required | Optional | Blocked examples |
|---|---|---|---|
| FaceMakeup | Decal containing WrapTextureTransfer named WrapTextureTransfer | Skin thumbnail | Accessory, MeshPart, ObjectValue |
| EyeMakeup | Decal containing WrapTextureTransfer named WrapTextureTransfer | Skin thumbnail | Accessory, MeshPart, ObjectValue |
| LipMakeup | Decal containing WrapTextureTransfer named WrapTextureTransfer | Skin thumbnail | Accessory, MeshPart, ObjectValue |

The [makeup schema](sources/UGCValidation/util/createMakeupSchema.lua) permits one direct Configuration named ThumbnailConfiguration with one required Color3Value named SkinColorValue. No other children are declared.

## Body and dynamic head

| AssetType | Root | Required MeshPart names | Blocked examples |
|---|---|---|---|
| DynamicHead | MeshPart itself | Head | Part, SpecialMesh, WrapLayer |
| LeftArm | Folder | LeftUpperArm, LeftLowerArm, LeftHand | Part, SpecialMesh, WrapLayer |
| LeftLeg | Folder | LeftUpperLeg, LeftFoot, LeftLowerLeg | Part, SpecialMesh, WrapLayer |
| RightArm | Folder | RightHand, RightUpperArm, RightLowerArm | Part, SpecialMesh, WrapLayer |
| RightLeg | Folder | RightLowerLeg, RightFoot, RightUpperLeg | Part, SpecialMesh, WrapLayer |
| Torso | Folder | LowerTorso, UpperTorso | Part, SpecialMesh, WrapLayer |

Each [body MeshPart](sources/UGCValidation/util/createIndividualBodyPartSchema.lua) requires a StringValue named AvatarPartScaleType, a WrapTarget named WrapTarget, the part name, or the part name followed by WrapTarget, and the attachments below. One SurfaceAppearance named SurfaceAppearance is optional. [DynamicHead](sources/UGCValidation/util/createDynamicHeadMeshPartSchema.lua) additionally requires FaceControls named FaceControls. The other five asset types require their MeshParts directly under the Folder.

| MeshPart | Base Attachment slots, one per name |
|---|---|
| Head | FaceCenterAttachment, FaceFrontAttachment, HairAttachment, HatAttachment, NeckRigAttachment |
| LeftUpperArm | LeftElbowRigAttachment, LeftShoulderAttachment, LeftShoulderRigAttachment |
| LeftLowerArm | LeftElbowRigAttachment, LeftWristRigAttachment |
| LeftHand | LeftGripAttachment, LeftWristRigAttachment |
| LeftUpperLeg | LeftHipRigAttachment, LeftKneeRigAttachment |
| LeftFoot | LeftAnkleRigAttachment, LeftFootAttachment |
| LeftLowerLeg | LeftAnkleRigAttachment, LeftKneeRigAttachment |
| RightHand | RightGripAttachment, RightWristRigAttachment |
| RightUpperArm | RightElbowRigAttachment, RightShoulderAttachment, RightShoulderRigAttachment |
| RightLowerArm | RightElbowRigAttachment, RightWristRigAttachment |
| RightLowerLeg | RightAnkleRigAttachment, RightKneeRigAttachment |
| RightFoot | RightAnkleRigAttachment, RightFootAttachment |
| RightUpperLeg | RightHipRigAttachment, RightKneeRigAttachment |
| LowerTorso | LeftHipRigAttachment, RightHipRigAttachment, RootRigAttachment, WaistBackAttachment, WaistCenterAttachment, WaistFrontAttachment, WaistRigAttachment |
| UpperTorso | BodyBackAttachment, BodyFrontAttachment, LeftCollarAttachment, LeftShoulderRigAttachment, NeckAttachment, NeckRigAttachment, RightCollarAttachment, RightShoulderRigAttachment, WaistRigAttachment |

**Conditional rig rules.** When the [extended rig schema](sources/UGCValidation/util/R15plusUtils.lua) applies, HumanoidRigDescription named HumanoidRigDescription is optional or required depending on enforcement. Hands can also include DigitsRigDescription named DigitsRigDescription or LeftHandDescription or RightHandDescription for the corresponding side. Attachments represented in the bone schema become optional at MeshPart level. Shoulder rig attachments can contain one Attachment named JointRotation. Only the part-specific Bone names are admitted as optional slots. Their deeper hierarchy has [separate rig checks](sources/UGCValidation/validationFolders/HrdBonesFollowSchema/HrdBonesFollowSchema.lua). These conditional rules were read from source.

**Selection.** [SingleInstanceSelected](sources/UGCValidation/validationFolders/SingleInstanceSelected/SingleInstanceSelected.lua) requires exactly three Folders for torso and limbs when folder enforcement applies. R15ArtistIntent and R15Fixed carry matching trees and R6 must be empty. [Duplicate validation](sources/UGCValidation/util/shouldValidateR15LegacyDuplicate.lua) can also check R15Fixed against the schema. Otherwise select a single asset root.

## Animations

The [animation schema](sources/UGCValidation/util/createAnimationSchema.lua) requires a Folder named R15Anim and the [named StringValue children](sources/UGCValidation/Constants.lua#L647) below. No extra folders or direct Animation children belong under R15Anim.

| AssetType | Required StringValue names | Children of each StringValue |
|---|---|---|
| ClimbAnimation | climb | One Animation with no children |
| FallAnimation | fall | One Animation with no children |
| IdleAnimation | idle | One or two Animation instances, each with optional NumberValue named Weight |
| JumpAnimation | jump | One Animation with no children |
| RunAnimation | run | One Animation with no children |
| SwimAnimation | swim and swimidle | One Animation with no children |
| WalkAnimation | walk | One Animation with no children |

[EmoteAnimation](sources/UGCValidation/util/createEmoteSchema.lua) requires an Animation root. Each of these direct NumberValue children is optional once per name. ThumbnailCharacterRotation, ThumbnailHorizontalOffset, ThumbnailKeyframe, ThumbnailVerticalOffset, ThumbnailZoom, ThumbnailTime and ThumbnailFieldOfView. Weight and StringValue are unexpected here.

**Referenced animation data.** The [curve type check](sources/UGCValidation/validationFolders/CurveAnimAllowedTypes/CurveAnimAllowedTypes.lua) considers MarkerCurve, AnimationRigData, Folder, Vector3Curve, EulerRotationCurve and FloatCurve, with ObjectValue conditional. [Strict matching](sources/UGCValidation/validationFolders/CurveAnimStrictSchema/CurveAnimStrictSchema.lua) additionally constrains placement and disallows duplicate body folders. The [curve tree](sources/UGCValidation/util/buildStaticCurveAnimationSchema.lua) requires AnimationRigData and a HumanoidRootPart Folder, with optional MarkerCurve. Body and bone folders carry position and rotation curves with optional X/Y/Z FloatCurve axes, and facial channels have their own named FloatCurve slots. [Script checks](sources/UGCValidation/validationFolders/CurveAnimNoScripts/CurveAnimNoScripts.lua) also apply. These are separate from the uploaded Animation instance.

## Bundles

[Bundle assembly](sources/UGCValidation/validationSystem/ValidationManager.lua#L720) builds a validation root from the submitted members. The [bundle generator](sources/UGCValidation/util/CreateExpectedSchema.lua#L30) combines their schemas.

| Category | Validation root | Accepted direct children | Unexpected examples |
|---|---|---|---|
| FULL_BODY | Folder | Each selected member schema, flattening the contents of Folder members into the root | Extra nested limb Folder, loose Part |
| BOTH_SHOES | Folder | Left and right shoe Accessory trees for a pair, each following its layered layout | Loose Handle, Model |
| ANIMATION_PACK | Model | Seven Folder slots named R15Anim, one per animation entry in Constants | Eighth Folder, direct Animation |

Animation pack matching checks the seven folder slots at this level. Use the individual animation rules for their contents. Combined body and shoe schemas depend on the submitted members. Bundle completeness, property values, content permissions and mesh quality require separate validation.

## Scope

The table covers all 19 observed accessory entries, six body entries, three makeup types, seven locomotion types and one emote. EarAccessory and EyeAccessory were absent from the captured accessory rules. Classic Shirt, Pants and TShirt differ from their layered Accessory counterparts. Generic Animation, DeathAnimation, PoseAnimation and MoodAnimation have no individual mapping in this package's animation table. An unmapped type has no inferred allowlist here. The reference describes this Studio build and cannot certify a Marketplace upload.
