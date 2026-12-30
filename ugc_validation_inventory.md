# Shipped UGC validation module catalogue

Source root: `sources/UGCValidation`

Static regex inventory; comments can contain calls. No Luau execution, flag evaluation, or complete parser resolution.

Counts describe files shipped in this build, not tests enabled for a particular upload.

An empty category extraction may mean an expression defines categories. Calls listed here are direct textual references; helper calls and other services are not expanded.

## validationFolders

| Module | Categories extracted | Direct UGCValidationService references |
|---|---|---|
| [AnimationPackNoDuplicateIds](<sources/UGCValidation/validationFolders/AnimationPackNoDuplicateIds/AnimationPackNoDuplicateIds.lua>) | ANIMATION_PACK | None extracted |
| [AnimationWeightPositive](<sources/UGCValidation/validationFolders/AnimationWeightPositive/AnimationWeightPositive.lua>) | ANIMATION | None extracted |
| [ArchivableRequired](<sources/UGCValidation/validationFolders/ArchivableRequired/ArchivableRequired.lua>) | Expression / none extracted | None extracted |
| [AssetBoundsValid](<sources/UGCValidation/validationFolders/AssetBoundsValid/AssetBoundsValid.lua>) | DYNAMIC_HEAD, FULL_BODY, TORSO_AND_LIMBS | None extracted |
| [AssetOpacityValid](<sources/UGCValidation/validationFolders/AssetOpacityValid/AssetOpacityValid.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | None extracted |
| [AttachmentBoundsValid](<sources/UGCValidation/validationFolders/AttachmentBoundsValid/AttachmentBoundsValid.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | None extracted |
| [AttachmentOrientationsValid](<sources/UGCValidation/validationFolders/AttachmentOrientationsValid/AttachmentOrientationsValid.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | None extracted |
| [AttributesAllowed](<sources/UGCValidation/validationFolders/AttributesAllowed/AttributesAllowed.lua>) | Expression / none extracted | None extracted |
| [BodyBlockingTestsPass](<sources/UGCValidation/validationFolders/BodyBlockingTestsPass/BodyBlockingTestsPass.lua>) | DYNAMIC_HEAD, FULL_BODY, TORSO_AND_LIMBS | None extracted |
| [BodyMeshSizesConsistent](<sources/UGCValidation/validationFolders/BodyMeshSizesConsistent/BodyMeshSizesConsistent.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | None extracted |
| [BodyPartCageDistanceValid](<sources/UGCValidation/validationFolders/BodyPartCageDistanceValid/BodyPartCageDistanceValid.lua>) | FULL_BODY | CalculateBodyMaxCageDistance |
| [BodySkinnedToSchema](<sources/UGCValidation/validationFolders/BodySkinnedToSchema/BodySkinnedToSchema.lua>) | TORSO_AND_LIMBS | GetSkinnedJointNamesFromEditableMesh |
| [BoneCFramesInBounds](<sources/UGCValidation/validationFolders/BoneCFramesInBounds/BoneCFramesInBounds.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | None extracted |
| [BoundingBoxAccurate](<sources/UGCValidation/validationFolders/BoundingBoxAccurate/BoundingBoxAccurate.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | None extracted |
| [CageMeshDistanceBounded](<sources/UGCValidation/validationFolders/CageMeshDistanceBounded/CageMeshDistanceBounded.lua>) | LAYERED_CLOTHING | CalculateAverageEditableCageMeshDistance |
| [CageModifiedAreaValid](<sources/UGCValidation/validationFolders/CageModifiedAreaValid/CageModifiedAreaValid.lua>) | LAYERED_CLOTHING | CalculateEditableMeshModifiedCageBoundingBox, CalculateEditableMeshNumModifiedCageUVsInSet, GetEditableMeshVerts |
| [CageUVAreaValid](<sources/UGCValidation/validationFolders/CageUVAreaValid/CageUVAreaValid.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | ValidateEditableMeshCageUVTriangleArea |
| [CageUVCountValid](<sources/UGCValidation/validationFolders/CageUVCountValid/CageUVCountValid.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | CalculateEditableMeshUniqueUVCount |
| [CageUVNoDuplicates](<sources/UGCValidation/validationFolders/CageUVNoDuplicates/CageUVNoDuplicates.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING | ValidateEditableMeshUVDuplicates |
| [CageUVValuesCorrect](<sources/UGCValidation/validationFolders/CageUVValuesCorrect/CageUVValuesCorrect.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | ValidateEditableMeshUVValuesInReference |
| [CollisionFidelityCorrect](<sources/UGCValidation/validationFolders/CollisionFidelityCorrect/CollisionFidelityCorrect.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | None extracted |
| [ContentNotEditable](<sources/UGCValidation/validationFolders/ContentNotEditable/ContentNotEditable.lua>) | Expression / none extracted | None extracted |
| [CurveAnimAllowedTypes](<sources/UGCValidation/validationFolders/CurveAnimAllowedTypes/CurveAnimAllowedTypes.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimBoneHierarchyValid](<sources/UGCValidation/validationFolders/CurveAnimBoneHierarchyValid/CurveAnimBoneHierarchyValid.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimBonesAllowed](<sources/UGCValidation/validationFolders/CurveAnimBonesAllowed/CurveAnimBonesAllowed.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimBonesHaveValidNames](<sources/UGCValidation/validationFolders/CurveAnimBonesHaveValidNames/CurveAnimBonesHaveValidNames.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimBonesHaveValidParents](<sources/UGCValidation/validationFolders/CurveAnimBonesHaveValidParents/CurveAnimBonesHaveValidParents.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimBonesRotationOnly](<sources/UGCValidation/validationFolders/CurveAnimBonesRotationOnly/CurveAnimBonesRotationOnly.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimBoundsValid](<sources/UGCValidation/validationFolders/CurveAnimBoundsValid/CurveAnimBoundsValid.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimDataAvailable](<sources/UGCValidation/validationFolders/CurveAnimDataAvailable/CurveAnimDataAvailable.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimFrameDataSensible](<sources/UGCValidation/validationFolders/CurveAnimFrameDataSensible/CurveAnimFrameDataSensible.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimHierarchyCorrect](<sources/UGCValidation/validationFolders/CurveAnimHierarchyCorrect/CurveAnimHierarchyCorrect.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimJointRotationLimited](<sources/UGCValidation/validationFolders/CurveAnimJointRotationLimited/CurveAnimJointRotationLimited.lua>) | ANIMATION | None extracted |
| [CurveAnimJointsAnimated](<sources/UGCValidation/validationFolders/CurveAnimJointsAnimated/CurveAnimJointsAnimated.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimJointsManipulated](<sources/UGCValidation/validationFolders/CurveAnimJointsManipulated/CurveAnimJointsManipulated.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimLengthBounded](<sources/UGCValidation/validationFolders/CurveAnimLengthBounded/CurveAnimLengthBounded.lua>) | Expression / none extracted | None extracted |
| [CurveAnimLoopingRequired](<sources/UGCValidation/validationFolders/CurveAnimLoopingRequired/CurveAnimLoopingRequired.lua>) | ANIMATION | None extracted |
| [CurveAnimMarkerCurvesLimited](<sources/UGCValidation/validationFolders/CurveAnimMarkerCurvesLimited/CurveAnimMarkerCurvesLimited.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimNoScripts](<sources/UGCValidation/validationFolders/CurveAnimNoScripts/CurveAnimNoScripts.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimNumericalDataValid](<sources/UGCValidation/validationFolders/CurveAnimNumericalDataValid/CurveAnimNumericalDataValid.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimPartsRotateOnlyIfBones](<sources/UGCValidation/validationFolders/CurveAnimPartsRotateOnlyIfBones/CurveAnimPartsRotateOnlyIfBones.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimPositionBounded](<sources/UGCValidation/validationFolders/CurveAnimPositionBounded/CurveAnimPositionBounded.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimRigDataPresent](<sources/UGCValidation/validationFolders/CurveAnimRigDataPresent/CurveAnimRigDataPresent.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimRotationBounded](<sources/UGCValidation/validationFolders/CurveAnimRotationBounded/CurveAnimRotationBounded.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimSpeedBounded](<sources/UGCValidation/validationFolders/CurveAnimSpeedBounded/CurveAnimSpeedBounded.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimStrictSchema](<sources/UGCValidation/validationFolders/CurveAnimStrictSchema/CurveAnimStrictSchema.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [CurveAnimTagsValid](<sources/UGCValidation/validationFolders/CurveAnimTagsValid/CurveAnimTagsValid.lua>) | ANIMATION, EMOTE_ANIMATION | None extracted |
| [DescendantIdsAllowed](<sources/UGCValidation/validationFolders/DescendantIdsAllowed/DescendantIdsAllowed.lua>) | Expression / none extracted | None extracted |
| [DescendantIdsNotMissing](<sources/UGCValidation/validationFolders/DescendantIdsNotMissing/DescendantIdsNotMissing.lua>) | Expression / none extracted | CanLoadAsset |
| [DescendantIdsPublished](<sources/UGCValidation/validationFolders/DescendantIdsPublished/DescendantIdsPublished.lua>) | Expression / none extracted | None extracted |
| [DynamicHeadControlsActive](<sources/UGCValidation/validationFolders/DynamicHeadControlsActive/DynamicHeadControlsActive.lua>) | DYNAMIC_HEAD | GetDynamicHeadEditableMeshInactiveControls |
| [DynamicHeadFacsPresent](<sources/UGCValidation/validationFolders/DynamicHeadFacsPresent/DynamicHeadFacsPresent.lua>) | DYNAMIC_HEAD | ValidateDynamicHeadEditableMesh |
| [EmissiveAreaChecks](<sources/UGCValidation/validationFolders/EmissiveAreaChecks/EmissiveAreaChecks.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, LAYERED_CLOTHING, RIGID_ACCESSORY, TORSO_AND_LIMBS | None extracted |
| [EmissiveMapAllowed](<sources/UGCValidation/validationFolders/EmissiveMapAllowed/EmissiveMapAllowed.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, LAYERED_CLOTHING, MAKEUP, RIGID_ACCESSORY, TORSO_AND_LIMBS | None extracted |
| [EmoteAnimationAttributesAccurate](<sources/UGCValidation/validationFolders/EmoteAnimationAttributesAccurate/EmoteAnimationAttributesAccurate.lua>) | EMOTE_ANIMATION | None extracted |
| [ExpectedRootSchema](<sources/UGCValidation/validationFolders/ExpectedRootSchema/ExpectedRootSchema.lua>) | Expression / none extracted | None extracted |
| [ExtentsWithinParent](<sources/UGCValidation/validationFolders/ExtentsWithinParent/ExtentsWithinParent.lua>) | TORSO_AND_LIMBS | None extracted |
| [FacsHeadConsistency](<sources/UGCValidation/validationFolders/FacsHeadConsistency/FacsHeadConsistency.lua>) | DYNAMIC_HEAD | GetMinAndMaxMeshSizeAcrossAllFacs |
| [FacsJointBoundsValid](<sources/UGCValidation/validationFolders/FacsJointBoundsValid/FacsJointBoundsValid.lua>) | DYNAMIC_HEAD | GetMaximalJointDistancesWithinFacs |
| [FacsJointCountBounded](<sources/UGCValidation/validationFolders/FacsJointCountBounded/FacsJointCountBounded.lua>) | DYNAMIC_HEAD | None extracted |
| [FacsNotDrivingSchema](<sources/UGCValidation/validationFolders/FacsNotDrivingSchema/FacsNotDrivingSchema.lua>) | DYNAMIC_HEAD | GetFacsDrivenJointNamesFromEditableMesh |
| [HrdBonesFollowSchema](<sources/UGCValidation/validationFolders/HrdBonesFollowSchema/HrdBonesFollowSchema.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | None extracted |
| [HrdPropertiesSensible](<sources/UGCValidation/validationFolders/HrdPropertiesSensible/HrdPropertiesSensible.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | None extracted |
| [HSRAssetStructureValid](<sources/UGCValidation/validationFolders/HSRAssetStructureValid/HSRAssetStructureValid.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, LAYERED_CLOTHING, TORSO_AND_LIMBS | None extracted |
| [HSRMeshIdsMatch](<sources/UGCValidation/validationFolders/HSRMeshIdsMatch/HSRMeshIdsMatch.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, LAYERED_CLOTHING, TORSO_AND_LIMBS | ValidateHSRMeshIds |
| [IndividualMeshPartBoundsValid](<sources/UGCValidation/validationFolders/IndividualMeshPartBoundsValid/IndividualMeshPartBoundsValid.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | None extracted |
| [InstanceTreeMatchesSchema](<sources/UGCValidation/validationFolders/InstanceTreeMatchesSchema/InstanceTreeMatchesSchema.lua>) | EMOTE_ANIMATION, EYEBROW_EYELASH, LAYERED_CLOTHING, MAKEUP, RIGID_ACCESSORY | None extracted |
| [JointRotationAttachmentsLimited](<sources/UGCValidation/validationFolders/JointRotationAttachmentsLimited/JointRotationAttachmentsLimited.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | None extracted |
| [LCDeformationWithinBounds](<sources/UGCValidation/validationFolders/LCDeformationWithinBounds/LCDeformationWithinBounds.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING | GetLayeredClothingPostDeformationSize, GetLayeredClothingPostDeformationSizeAsync |
| [LCSkinnedToSchema](<sources/UGCValidation/validationFolders/LCSkinnedToSchema/LCSkinnedToSchema.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING | GetEditableMeshSkinningTransferJointsInfo, GetSkinnedJointNamesFromEditableMesh |
| [LCWithinRenderBounds](<sources/UGCValidation/validationFolders/LCWithinRenderBounds/LCWithinRenderBounds.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING | IsDeformedLayeredClothingOutOfRenderBounds |
| [LeaderSkinnedVertsNearCageIslands](<sources/UGCValidation/validationFolders/LeaderSkinnedVertsNearCageIslands/LeaderSkinnedVertsNearCageIslands.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING | ValidateLeaderSkinnedVertsNearCageIslands |
| [LegsSeparated](<sources/UGCValidation/validationFolders/LegsSeparated/LegsSeparated.lua>) | FULL_BODY, TORSO_AND_LIMBS | None extracted |
| [MakeupDecalValid](<sources/UGCValidation/validationFolders/MakeupDecalValid/MakeupDecalValid.lua>) | MAKEUP | GetEditableImageSize |
| [MaterialsAllowed](<sources/UGCValidation/validationFolders/MaterialsAllowed/MaterialsAllowed.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, LAYERED_CLOTHING, RIGID_ACCESSORY, TORSO_AND_LIMBS | None extracted |
| [MeshBoundsValid](<sources/UGCValidation/validationFolders/MeshBoundsValid/MeshBoundsValid.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING, RIGID_ACCESSORY | GetEditableMeshVerts |
| [MeshSizePropertyCorrect](<sources/UGCValidation/validationFolders/MeshSizePropertyCorrect/MeshSizePropertyCorrect.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | None extracted |
| [MoveableAttachmentsExist](<sources/UGCValidation/validationFolders/MoveableAttachmentsExist/MoveableAttachmentsExist.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | None extracted |
| [NoCoplanarTriangles](<sources/UGCValidation/validationFolders/NoCoplanarTriangles/NoCoplanarTriangles.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, LAYERED_CLOTHING, RIGID_ACCESSORY, TORSO_AND_LIMBS | GetEditableMeshTriCount, IsEditableMeshNumCoplanarIntersectionsOverLimit |
| [NoExtraTags](<sources/UGCValidation/validationFolders/NoExtraTags/NoExtraTags.lua>) | Expression / none extracted | None extracted |
| [NoFACSOverrideData](<sources/UGCValidation/validationFolders/NoFACSOverrideData/NoFACSOverrideData.lua>) | DYNAMIC_HEAD | None extracted |
| [NoMeshBelowFeet](<sources/UGCValidation/validationFolders/NoMeshBelowFeet/NoMeshBelowFeet.lua>) | FULL_BODY | None extracted |
| [PoseCorrect](<sources/UGCValidation/validationFolders/PoseCorrect/PoseCorrect.lua>) | TORSO_AND_LIMBS | None extracted |
| [PropertiesSensible](<sources/UGCValidation/validationFolders/PropertiesSensible/PropertiesSensible.lua>) | Expression / none extracted | ValidatePropertiesSensible |
| [PropertyRequirementsValid](<sources/UGCValidation/validationFolders/PropertyRequirementsValid/PropertyRequirementsValid.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, LAYERED_CLOTHING, MAKEUP, RIGID_ACCESSORY, TORSO_AND_LIMBS | None extracted |
| [RigidSkinnedToSchema](<sources/UGCValidation/validationFolders/RigidSkinnedToSchema/RigidSkinnedToSchema.lua>) | RIGID_ACCESSORY | None extracted |
| [ScaleTypeValid](<sources/UGCValidation/validationFolders/ScaleTypeValid/ScaleTypeValid.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, LAYERED_CLOTHING, RIGID_ACCESSORY, TORSO_AND_LIMBS | None extracted |
| [SerializedAssetSizeBounded](<sources/UGCValidation/validationFolders/SerializedAssetSizeBounded/SerializedAssetSizeBounded.lua>) | Expression / none extracted | GetSerializedSizeExcludingCollisionAsync |
| [SingleInstanceSelected](<sources/UGCValidation/validationFolders/SingleInstanceSelected/SingleInstanceSelected.lua>) | Expression / none extracted | AreInstanceTreesEquivalent |
| [SurfaceAppearanceOpacityValid](<sources/UGCValidation/validationFolders/SurfaceAppearanceOpacityValid/SurfaceAppearanceOpacityValid.lua>) | RIGID_ACCESSORY | None extracted |
| [SurfaceAppearancePresent](<sources/UGCValidation/validationFolders/SurfaceAppearancePresent/SurfaceAppearancePresent.lua>) | DYNAMIC_HEAD, RIGID_ACCESSORY, TORSO_AND_LIMBS | None extracted |
| [SurfaceAppearanceTexturesBounded](<sources/UGCValidation/validationFolders/SurfaceAppearanceTexturesBounded/SurfaceAppearanceTexturesBounded.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING, RIGID_ACCESSORY | GetEditableImageSize |
| [SurfaceAreaBounded](<sources/UGCValidation/validationFolders/SurfaceAreaBounded/SurfaceAreaBounded.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, LAYERED_CLOTHING, RIGID_ACCESSORY, TORSO_AND_LIMBS | CalculateEditableMeshTotalSurfaceArea |
| [TexturePackConsistent](<sources/UGCValidation/validationFolders/TexturePackConsistent/TexturePackConsistent.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, LAYERED_CLOTHING, RIGID_ACCESSORY, TORSO_AND_LIMBS | DoesSurfaceAppearanceMatchTexturePackAsync |
| [TextureSizeBounded](<sources/UGCValidation/validationFolders/TextureSizeBounded/TextureSizeBounded.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, LAYERED_CLOTHING, RIGID_ACCESSORY, TORSO_AND_LIMBS | GetEditableImageSize |
| [ThumbnailConfigValid](<sources/UGCValidation/validationFolders/ThumbnailConfigValid/ThumbnailConfigValid.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING, RIGID_ACCESSORY | CheckEditableMeshInCameraFrustum |
| [TposeAdjustmentSensible](<sources/UGCValidation/validationFolders/TposeAdjustmentSensible/TposeAdjustmentSensible.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | GetExpectedTposeRotation |
| [TriangleAreaValid](<sources/UGCValidation/validationFolders/TriangleAreaValid/TriangleAreaValid.lua>) | DYNAMIC_HEAD, TORSO_AND_LIMBS | ValidateEditableMeshTriangleArea |
| [TriangleCountBounded](<sources/UGCValidation/validationFolders/TriangleCountBounded/TriangleCountBounded.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, LAYERED_CLOTHING, RIGID_ACCESSORY, TORSO_AND_LIMBS | GetEditableMeshTriCount |
| [VertexColorsOpaque](<sources/UGCValidation/validationFolders/VertexColorsOpaque/VertexColorsOpaque.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, LAYERED_CLOTHING, RIGID_ACCESSORY, TORSO_AND_LIMBS | ValidateEditableMeshVertColors |
| [VertexDensityBounded](<sources/UGCValidation/validationFolders/VertexDensityBounded/VertexDensityBounded.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING | GetEditableMeshMaxNearbyVerticesCollisions |
| [VerticesNotCoincident](<sources/UGCValidation/validationFolders/VerticesNotCoincident/VerticesNotCoincident.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING | GetEditableMeshVerticesSimilarityRate |
| [WrapTextureValid](<sources/UGCValidation/validationFolders/WrapTextureValid/WrapTextureValid.lua>) | MAKEUP | ValidateEditableMeshUVValuesInReference |

## assetQualityFolders

| Module | Categories extracted | Direct UGCValidationService references |
|---|---|---|
| [Measure_Animation_Duration](<sources/UGCValidation/assetQualityFolders/Measure_Animation_Duration/Measure_Animation_Duration.lua>) | EMOTE_ANIMATION | None extracted |
| [Measure_Cage_Distance_Head](<sources/UGCValidation/assetQualityFolders/Measure_Cage_Distance_Head/Measure_Cage_Distance_Head.lua>) | DYNAMIC_HEAD | None extracted |
| [Measure_Cage_Mesh_Distance](<sources/UGCValidation/assetQualityFolders/Measure_Cage_Mesh_Distance/Measure_Cage_Mesh_Distance.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING | None extracted |
| [Measure_Cage_Mesh_Distance_Avatar](<sources/UGCValidation/assetQualityFolders/Measure_Cage_Mesh_Distance_Avatar/Measure_Cage_Mesh_Distance_Avatar.lua>) | FULL_BODY | None extracted |
| [Measure_Cage_Part_Placement](<sources/UGCValidation/assetQualityFolders/Measure_Cage_Part_Placement/Measure_Cage_Part_Placement.lua>) | LAYERED_CLOTHING | None extracted |
| [Measure_Cage_Relevancy](<sources/UGCValidation/assetQualityFolders/Measure_Cage_Relevancy/Measure_Cage_Relevancy.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING | None extracted |
| [Measure_Cage_UV](<sources/UGCValidation/assetQualityFolders/Measure_Cage_UV/Measure_Cage_UV.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING | None extracted |
| [Measure_Cage_UV_Avatar](<sources/UGCValidation/assetQualityFolders/Measure_Cage_UV_Avatar/Measure_Cage_UV_Avatar.lua>) | FULL_BODY | None extracted |
| [Measure_Degen_Triangles](<sources/UGCValidation/assetQualityFolders/Measure_Degen_Triangles/Measure_Degen_Triangles.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, FULL_BODY, LAYERED_CLOTHING, RIGID_ACCESSORY | None extracted |
| [Measure_Dynamic_Head](<sources/UGCValidation/assetQualityFolders/Measure_Dynamic_Head/Measure_Dynamic_Head.lua>) | DYNAMIC_HEAD | None extracted |
| [Measure_Dynamic_Head_ML_Hybrid](<sources/UGCValidation/assetQualityFolders/Measure_Dynamic_Head_ML_Hybrid/Measure_Dynamic_Head_ML_Hybrid.lua>) | DYNAMIC_HEAD | None extracted |
| [Measure_Joint_Number](<sources/UGCValidation/assetQualityFolders/Measure_Joint_Number/Measure_Joint_Number.lua>) | FULL_BODY | None extracted |
| [Measure_Mesh_Island_ML](<sources/UGCValidation/assetQualityFolders/Measure_Mesh_Island_ML/Measure_Mesh_Island_ML.lua>) | FULL_BODY | None extracted |
| [Measure_Mesh_Island_Volume](<sources/UGCValidation/assetQualityFolders/Measure_Mesh_Island_Volume/Measure_Mesh_Island_Volume.lua>) | DYNAMIC_HEAD, FULL_BODY | None extracted |
| [Measure_Mesh_Manifold](<sources/UGCValidation/assetQualityFolders/Measure_Mesh_Manifold/Measure_Mesh_Manifold.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, FULL_BODY, LAYERED_CLOTHING, RIGID_ACCESSORY | None extracted |
| [Measure_Mesh_Outside_OuterCage](<sources/UGCValidation/assetQualityFolders/Measure_Mesh_Outside_OuterCage/Measure_Mesh_Outside_OuterCage.lua>) | EYEBROW_EYELASH, LAYERED_CLOTHING | None extracted |
| [Measure_Mesh_Watertight](<sources/UGCValidation/assetQualityFolders/Measure_Mesh_Watertight/Measure_Mesh_Watertight.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, FULL_BODY, LAYERED_CLOTHING, RIGID_ACCESSORY | None extracted |
| [Measure_Texture_Complexity](<sources/UGCValidation/assetQualityFolders/Measure_Texture_Complexity/Measure_Texture_Complexity.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, FULL_BODY, LAYERED_CLOTHING, RIGID_ACCESSORY | None extracted |
| [Measure_Texture_Resolution](<sources/UGCValidation/assetQualityFolders/Measure_Texture_Resolution/Measure_Texture_Resolution.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, FULL_BODY, LAYERED_CLOTHING, RIGID_ACCESSORY | None extracted |
| [Measure_Triangle_Intersection](<sources/UGCValidation/assetQualityFolders/Measure_Triangle_Intersection/Measure_Triangle_Intersection.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, FULL_BODY, LAYERED_CLOTHING, RIGID_ACCESSORY | None extracted |
| [Measure_UV_Bound](<sources/UGCValidation/assetQualityFolders/Measure_UV_Bound/Measure_UV_Bound.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, FULL_BODY, LAYERED_CLOTHING, RIGID_ACCESSORY | None extracted |
| [Measure_Vertex_Similarity](<sources/UGCValidation/assetQualityFolders/Measure_Vertex_Similarity/Measure_Vertex_Similarity.lua>) | DYNAMIC_HEAD, EYEBROW_EYELASH, FULL_BODY, LAYERED_CLOTHING, RIGID_ACCESSORY | None extracted |
