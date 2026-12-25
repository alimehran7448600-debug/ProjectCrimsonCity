# Project Crimson City — Technical Design Document (TDD)

**Document Version:** 1.0 (Phase 1 Draft — Pending Approval)  
**Target Engine:** Unreal Engine 5.5 (Recommended Baseline; UE 5.4 LTS fully compatible with zero feature regressions)  
**Languages:** C++20 (core simulation, subsystems, replication-ready interfaces, performance-critical AI/physics) + Blueprints (mission graphs, UI layout, FX wiring, rapid iteration)  
**Project Name:** `ProjectCrimsonCity.uproject`  

---

## 1. Environment & Tooling Reality Check

Per Rule 2 (no fake demonstrations), this TDD separates:
1. **Design & Code Workspace (Current Cloud VM):** Headless Linux, 4 vCPU, 15 GiB RAM, 85 GiB free storage. Supports Git version control, C++ headers/source authoring, `.uproject`/`.Build.cs`/`.ini` authoring, JSON/CSV DataTables, Python Unreal Editor automation scripts, and static consistency tests.
2. **Required Build & Profiling Workstation (Phase 2+ Compilation & Testing):**
   - **PC Dev Host:** Windows 11 64-bit, 8+ core CPU (Ryzen 7 / i7+), 32–64 GiB RAM (World Partition baking/HLOD), RTX 3070/4070+ GPU (12 GiB VRAM min for Lumen/VSM profiling), 500 GiB NVMe SSD, Visual Studio 2022 (`17.8+`) with Game Development with C++.
   - **Android Packaging Toolchain:** Android Studio Flamingo/Koala+, Android SDK 34/35, NDK `r26b` (or engine-pinned version), OpenJDK 17, Gradle.
   - **Physical Test Devices (Minimum 3 Tiers):**
     - *Android Low Tier:* 4–6 GiB RAM, Snapdragon 695 / Helio G99 / equivalent (target 30 FPS).
     - *Android Mid Tier:* 8 GiB RAM, Snapdragon 7+ Gen 2 / 870 / Tensor G2 (target 30–45 FPS).
     - *Android High Tier:* 12+ GiB RAM, Snapdragon 8 Gen 2/3 / Dimensity 9200+ (target 60 FPS / High preset).

---

## 2. Project & Modular C++ Architecture

All runtime logic is isolated into **11 cohesive Runtime Modules** + **1 Editor Module** so systems can be compiled, unit-tested, expanded, or swapped without cyclic dependencies.

```
ProjectCrimsonCity/
├── ProjectCrimsonCity.uproject
├── Config/
│   ├── DefaultEngine.ini          # World Partition, RHI, Rendering defaults
│   ├── DefaultGame.ini            # Packaging, Maps, Build info
│   ├── DefaultInput.ini           # Enhanced Input binding defaults
│   ├── DefaultScalability.ini     # PC Low/Med/High/Ultra CVars
│   ├── DefaultDeviceProfiles.ini  # Android Low/Mid/High overrides & ASTC
│   └── DefaultGameplayTags.ini    # Central tag taxonomy
├── Content/
│   ├── Crimson/                   # All original assets (no root clutter)
│   │   ├── Core/
│   │   ├── World/                 # Maps, WP Data Layers, HLODs, Foliage
│   │   ├── Characters/
│   │   ├── Vehicles/
│   │   ├── AI/
│   │   ├── Combat/
│   │   ├── Missions/
│   │   ├── Economy/
│   │   ├── Environment/           # Sky, Weather, Water, Audio
│   │   ├── UI/                    # CommonUI + Touch HUD + TideOS Phone
│   │   └── Data/                  # DataAssets, DataTables, Curves
│   └── ThirdParty/                # Isolated external plugins/packs if approved
├── Docs/
│   ├── Phase1/ ... Phase12/
│   └── Validation/
├── Scripts/                       # Python UE5 Editor automation & validation
└── Source/
    ├── ProjectCrimsonCity.Target.cs
    ├── ProjectCrimsonCityEditor.Target.cs
    ├── CrimsonCore/               # Shared types, GameplayTags, SaveGame, Settings, Audio mgr
    ├── CrimsonWorld/              # District registry, Streaming helper, POI, FastTravel, Boundaries
    ├── CrimsonCharacter/          # Tom Calder pawn, movement, climb/swim, 3P/1P camera, interact
    ├── CrimsonVehicles/           # Chaos wheeled base, boats, heli/air, garage, damage, traffic spline
    ├── CrimsonAI/                 # Shared NPC brain, schedules, Smart Objects, Crowd LOD manager
    ├── CrimsonPolice/             # Evidence/Witness bus, Wanted subsystem, Dispatch, Pursuit states
    ├── CrimsonCombat/             # Weapons, ballistics, recoil, melee, cover, health/stamina, armor
    ├── CrimsonMissions/           # Mission state machine, Objectives, Dialogue, Sequencer bridge
    ├── CrimsonEconomy/            # Cash/Bank/Laundering, Shops, Properties, Dealerships, Activities
    ├── CrimsonEnvironment/        # Time of Day, Weather state machine, Wetness MPC, Ambient audio
    ├── CrimsonUI/                 # CommonUI viewmodels, Minimap, TideOS, Touch Controls, Graphics UI
    └── CrimsonEditor/             # Editor-only validators, asset naming lint, WP cell checks
```

### 2.1 Dependency Rules (Strict Acyclic Graph)
- **Foundation Layer:** `CrimsonCore` (depends only on UE Engine modules + `GameplayTags`, `EnhancedInput`, `CommonUI`).
- **World & Environment Layer:** `CrimsonWorld`, `CrimsonEnvironment` → depend on `CrimsonCore`.
- **Gameplay Actor Layer:** `CrimsonCharacter`, `CrimsonVehicles`, `CrimsonCombat`, `CrimsonEconomy` → depend on `CrimsonCore`, `CrimsonWorld` (interfaces only where cross-talk is needed).
- **Simulation & AI Layer:** `CrimsonAI` → `CrimsonCore`, `CrimsonWorld`, `CrimsonVehicles` (traffic interface). `CrimsonPolice` → `CrimsonCore`, `CrimsonAI`, `CrimsonWorld`, `CrimsonCombat` (perception hooks).
- **Narrative Layer:** `CrimsonMissions` → `CrimsonCore`, `CrimsonWorld`, `CrimsonEconomy`, `CrimsonPolice`, `CrimsonAI` (event bus via `UGameInstanceSubsystem`).
- **Presentation Layer:** `CrimsonUI` → reads ViewModels/delegates from all gameplay subsystems (zero gameplay logic inside UMG Blueprints).
- **Communication Rule:** Cross-module events use **Gameplay Message Router / Event Bus** (`UCrimsonEventSubsystem`) keyed by `FGameplayTag` (e.g., `Event.Crime.Gunfire`, `Event.Mission.Completed`, `Event.Weather.RainStarted`), preventing hard class coupling.

### 2.2 Required Unreal Engine 5 Plugins
- **Enabled Core:** `EnhancedInput`, `CommonUI`, `WorldPartitionHLODUtilities`, `ChaosVehiclesPlugin`, `Water`, `Niagara`, `SmartObjects`, `StateTree` (or `BehaviorTree` + `EQS`), `AIModule`, `MetaSound`, `AudioModulation`, `GameplayTagsEditor`, `ModelViewViewModel`, `MovieRenderPipeline` (editor-only), `AndroidDeviceProfileSelector`, `AndroidPermission`.
- **Optional PC-Only / Conditional:** `HairStrands` (Groom — automatically swapped to Hair Cards on Android via LOD/DeviceProfile), `FSR3` / `DLSS` (Windows optional build flag), `ChaosFlesh` (disabled on Android).
- **Deliberately Avoided for Android Stability:** Experimental `MassEntity` GPU crowds, `Substrate` materials (until production-ready on Vulkan Mobile), `PCG` runtime generation on Android (use PCG strictly at **Editor bake-time** into instanced static meshes!).

---

## 3. PC vs. Android Feature Parity & Fallback Matrix

**Core Rule (Rule 6 & 12):** Never delete a gameplay feature on Android. Replace expensive rendering/simulation implementations with platform-appropriate equivalents.

| Feature | PC Configuration (DX12 SM6) | Android Configuration (Vulkan / ES3.1 Fallback) |
|---|---|---|
| **Geometry** | **Nanite** enabled for static architecture, rocks, modular kits (fallback LODs retained for compatibility) | **Static Mesh LODs (LOD0–LOD3)** + **Hierarchical Instanced Static Meshes (HISM)**; zero Nanite |
| **Global Illumination** | **Lumen GI** (Software RT default; Hardware RT Ultra option) | **Baked Lightmaps / Stationary Skylight + Volumetric Lightmap (VLM)** + dynamic sun shadow tinting |
| **Reflections** | **Lumen Reflections** + SSR + planar water option | **Reflection Capture Cubes (Box/Sphere)** + mobile roughness mip cubemaps + simplified water Fresnel |
| **Shadows** | **Virtual Shadow Maps (VSM)** | **Cascaded Shadow Maps (CSM)** — 2–3 cascades, 512–2048 res by tier, distance field shadows off |
| **Hair / Skin** | Groom Strands (LOD0–1) + Subsurface Profile skin shader | Pre-baked Alpha-tested **Hair Cards** + Mobile Subsurface/Wrapped diffuse approximation |
| **Water / Ocean** | UE5 Water plugin + Gerstner waves + foam/refraction | Simplified Gerstner shader + opaque/depth-fade tint + scrolling normal map + planar-free shoreline |
| **Clouds & Fog** | Volumetric Clouds + Volumetric Exponential Height Fog | **Dynamic Sky Dome LUT + Layered Cloud Cards** + linear/exponential height fog (no volumetric) |
| **Weather / Rain** | GPU Niagara rain + dynamic screen/road wetness + puddles (MPC) | CPU/Lightweight Niagara local rain ring around camera + **Material Parameter Collection** roughness/albedo darken (cheaper shader) |
| **Textures** | BC7 / DXT5, Virtual Texturing (`RVT`/`SVT`) optional, 2K–4K hero | **ASTC (4x4 / 6x6 / 8x8)** compression, mip-bias capped at `512–1024` (Low/Mid) or `1024–2048` (High) |
| **Post-Processing** | ACES Filmic, Bloom, Motion Blur toggle, GTAO, Chromatic/Film Grain toggle, TSR | ACES mobile tonemapper, cheap Bloom, **AO baked into textures**, FXAA/MSAA or Mobile Temporal AA, blur off |
| **Physics / Vehicles** | Chaos Vehicles 60 Hz substep, full tire trace decals + debris | Chaos Vehicles 30–60 Hz async tick, pooled tire smoke/marks capped, simplified chassis collider |
| **NPC Crowd Cap** | 40 (Low) / 60 (Med) / 85 (High) / 110 (Ultra) active near player | 12 (Low) / 18 (Mid) / 26 (High) active near player |
| **Traffic Vehicle Cap** | 25 (Low) / 40 (Med) / 55 (High) / 70 (Ultra) active | 8 (Low) / 12 (Mid) / 18 (High) active |
| **Police Active Cap** | Up to 42 units + 2 heli + 4 boats | Up to 10 (Low) / 14 (Mid) / 20 (High) units + 1 heli + 2 boats |
| **Frame Rate Target** | 60 FPS @ 1440p High (RTX 3070 class); 120 FPS unlocked option | 30 FPS Stable (Low/Mid), 45–60 FPS (High); **Thermal auto-throttle step-down** |
| **Controls** | KBM + DualSense/Xbox Gamepad auto-switch | **Customizable Virtual Touch Layout** + Bluetooth Gamepad auto-detection |

### 3.1 Mobile Thermal & Battery Management
- Monitor Android `ThermalManager` / frame-time delta rolling average (5-second window).
- **Thermal Level `LIGHT`/`MODERATE`:** Drop dynamic resolution scale smoothly (`100% → 85% → 75%`), halve Niagara particle spawn rate, tighten HLOD swap bias by 15%.
- **Thermal Level `SEVERE`:** Cap FPS to `30`, reduce NPC/Traffic budget by 35%, switch shadows to 1–2 cascades, notify user discreetly via toast.
- **Battery Saver Toggle:** User-selectable 30 FPS cap + reduced screen-space effects.

---

## 4. Open-World Streaming & World Partition Design

- **World Dimensions:** `6.144 km × 6.144 km` total playable + ocean buffer (`2048 × 2048` Landscape heightfield with `3 m` vertex spacing or `4033 × 4033` tiled proxies; inner sea boundary + natural coastal cliff/open-water coastguard turnback boundary).
- **World Partition Runtime Grid Layout:**
  - `Grid_Main` (Architecture, streets, props, sidewalks): **Cell Size `128 m`**, **Loading Range `384 m` (PC) / `256 m` (Android)**.
  - `Grid_FarLandmarks` (Skyscrapers, bridge towers, radio masts, cranes): **Cell Size `512 m`**, **Loading Range `1536 m` (PC) / `1024 m` (Android)**.
  - `Grid_MicroProps` (Trash cans, street signs, bollards, interior clutter): **Cell Size `64 m`**, **Loading Range `160 m` (PC) / `110 m` (Android)**.
- **Data Layers (Dynamic Toggling):**
  - `DL_BaseCity` (always loaded)
  - `DL_TimeOfDay_Neon` (nighttime storefront signage & streetlights)
  - `DL_Interior_<BuildingID>` (streamed on proximity/door threshold for enterable interiors like Police HQ, Hospital lobby, Solstice Mall, Safe Houses, Nightclubs)
  - `DL_Mission_<ID>` (temporary mission props, roadblocks, heist equipment — unloaded cleanly upon mission end!)
  - `DL_Weather_Storm` (storm drains, tarp flaps, debris decals)
- **HLOD Architecture (2 Layers):**
  - `HLOD0_Instanced` — merged foliage/props within district cells (reduces draw calls drastically on Android).
  - `HLOD1_Simplified` — proxy merged simplified meshes + baked atlas textures (256–512 px) beyond `384 m` (PC) / `256 m` (Android).
- **Collision Strategy:**
  - Buildings/Sidewalks: Simplified convex hull/box primitives (`UCX_` prefixes); **Complex-as-Simple forbidden** on dynamic meshes or urban streets except curated terrain ramps.
  - Road Surfaces: Dedicated physical materials (`PM_Asphalt_Dry`, `PM_Asphalt_Wet`, `PM_Concrete`, `PM_Gravel`, `PM_Sand`, `PM_MetalGrate`) queried for both Chaos tire grip and footstep/ricochet audio.
  - Enterable Building Transitions: Seamless streaming volume doorways (preferred) with occluded airlock hallway/elevator fallback for heavy interiors like Meridian Vault or Hospital floors.

---

## 5. Performance & Memory Budgets

| Metric | PC High (1440p, 60 FPS) | PC Low (1080p, 60 FPS) | Android High (1080p/85%, 60 FPS) | Android Mid (720–900p, 30 FPS) | Android Low (720p, 30 FPS) |
|---|---|---|---|---|---|
| **Frame Budget** | `16.6 ms` | `16.6 ms` | `16.6 ms` | `33.3 ms` | `33.3 ms` |
| **Game Thread** | `≤ 6.0 ms` | `≤ 5.5 ms` | `≤ 6.5 ms` | `≤ 11.0 ms` | `≤ 12.0 ms` |
| **Render Thread** | `≤ 5.5 ms` | `≤ 5.0 ms` | `≤ 5.0 ms` | `≤ 9.0 ms` | `≤ 10.0 ms` |
| **GPU Frame** | `≤ 14.5 ms` | `≤ 14.5 ms` | `≤ 14.0 ms` | `≤ 26.0 ms` | `≤ 28.0 ms` |
| **Total RAM (Peak)** | `≤ 12 GB` | `≤ 8 GB` | `≤ 5.5 GB` | `≤ 3.8 GB` | `≤ 2.6 GB` |
| **VRAM / Texture Pool** | `≤ 6.5 GB` (`3 GB` pool) | `≤ 3.5 GB` (`1.5 GB` pool) | `≤ 1.4 GB` texture pool | `≤ 800 MB` texture pool | `≤ 500 MB` texture pool |
| **Draw Calls / Frame** | `≤ 3,500` | `≤ 2,200` | `≤ 900` | `≤ 600` | `≤ 400` |
| **Visible Triangles** | `≤ 15M` (Nanite virtualized) | `≤ 3.5M` | `≤ 1.2M` | `≤ 700K` | `≤ 400K` |
| **APK / Install Size** | `≤ 65 GB` target (modular) | Same | Base APK `≤ 1.8 GB` + OBB/PAD asset packs `≤ 8–12 GB` | Same | Same |

---

## 6. Key Gameplay Subsystem Designs

### 6.1 Character & Animation (`CrimsonCharacter`)
- **Character Controller:** Custom `ACrimsonCharacter` inheriting `ACharacter` with enhanced `UCrimsonMovementComponent` (vault, ledge climb, swim buoyancy, crouch-slide, soft-cover snap).
- **Animation Architecture:**
  - `ABP_CrimsonHero` using modular Linked Anim Layers: `LocomotionLayer`, `CombatLayer`, `CoverLayer`, `TraversalLayer`, `VehicleEntryLayer`, `SwimLayer`.
  - **PC Motion Matching (Pose Search)** toggleable in `ABP`, with classic **BlendSpace + State Machine** fallback guaranteeing identical responsiveness & lower CPU overhead on Android!
  - Full-body / Foot **Control Rig IK** (`CR_FootPlacement`) for uneven stairs/slopes + Two-Bone Hand IK for steering wheel, weapon foregrips, and door handles.

### 6.2 Vehicle System (`CrimsonVehicles`)
- Base class `ACrimsonVehicleBase` wrapping `AChaosWheeledVehiclePawn` with modular components:
  - `UCrimsonVehicleTuningComponent` (loads `DA_VehicleSpec`: torque curve, gears, suspension stiffness, tire friction curve, brake bias).
  - `UCrimsonVehicleDamageComponent` (zone HP: Front, Rear, Left, Right, Engine, Fuel, Glass, 4 Tires; triggers VFX/smoke/material swap).
  - `UCrimsonVehicleAudioComponent` (MetaSound RPM-driven engine synthesis + turbo blowoff + tire scrub per physical material).
  - `UCrimsonVehicleLightComponent` (Headlights, High-beam, Brake, Reverse, Indicators, Emergency Lightbar).
  - `UCrimsonVehicleSeatComponent` (Entry/exit warp targets, obstruction raycast, camera blend).
- Non-wheeled vehicles share `ICrimsonDriveableInterface` so character entry, HUD, radio, garage saving, and AI commands stay unified: `ACrimsonBoatBase`, `ACrimsonHelicopterBase`, `ACrimsonAircraftBase`.

### 6.3 AI, Crowds & Police (`CrimsonAI` + `CrimsonPolice`)
- Shared `ACrimsonNPCBase` + `UCrimsonAIComponent` driving both civilians and law enforcement.
- **States:** `Idle/Schedule → Social/Work → Curious → Investigate → Flee/Cover (Civilian)` OR `Patrol → Investigate → Search → Pursuit → LostTarget → ReturnToPatrol (Police)`.
- **Evidence Bus (`UCrimsonWantedSubsystem`):**
  - Stores active `FCrimsonCrimeRecord` structs (Location, Timestamp, SuspectAppearanceHash, PlateID, SeverityScore, WitnessedByCamera/NPC).
  - Heat decays only when player breaks LOS + clears search zone; **swapping vehicle/plates or clothes** drops matching evidence confidence by 60–85%.
- **Navigation:** Dynamic NavMesh invokers around player + police cruisers (`NavigationInvokers` enabled so we never bake a massive monolithic 36 km² NavMesh!).

### 6.4 Combat (`CrimsonCombat`)
- Data-driven `UDA_WeaponDef` holding damage falloff curve, fire rate, recoil pitch/yaw curve, ADS FOV, reload montage (tactical vs empty), tracer/muzzle VFX, and penetration class.
- Hit validation via physical bone surface names (`Head`, `Torso`, `ArmorPlate`, `Limb`) triggering damage multipliers and hit-react montages.
- Cover evaluation uses directional cylinder/capsule sphere traces snapping character posture cleanly against tagged low/high cover geometry.

### 6.5 Save Game & State Persistence (`CrimsonCore`)
- **Format:** Versioned binary `USaveGame` (`UCrimsonSaveGame`, schema version integer + migration hooks so updates never corrupt old saves).
- **Slots:** 3 Manual Slots + 2 Rolling Autosave Slots + 1 Mission Checkpoint Buffer.
- **Saved State Payload:**
  - Player transform, health/armor/stamina, apparel ID, active weapon loadout, ammo.
  - Skill mastery counters, cash-on-hand, bank balance, dirty funds.
  - Owned properties, stored garage vehicle specs (customizations, paint, plate, damage flags).
  - World flags (`TMap<FGameplayTag, int32>`), mission states & objective indices, discovered POIs, collected lore items, radio state.
  - Time of day, weather state seed, police cooldown snapshot (cleared safely inside safe houses).
- **Cloud / Backup Safety:** Write to `.tmp` → fsync/flush → atomic rename to `.sav` + keep `.bak` copy. Optional Android Google Play Games / PC Steam Cloud wrapper ready.

### 6.6 Networking / Future Expansion Readiness
- Single-player primary (`ENetMode::NM_Standalone`).
- However, key gameplay actions run through clean **Command/Authority methods** (`TryPurchaseVehicle`, `ApplyWeaponDamage`, `RequestMissionState`) and DataAssets have stable `FPrimaryAssetId` keys so future DLC districts, co-op experiments, or live content packs integrate without tearing down core systems.

---

## 7. Security, Build & Version Control Strategy

- **Git + Git LFS:** Text code/configs/docs in standard Git; binary `.uasset`, `.umap`, `.fbx`, `.wav`, `.png`/`.tga` tracked via **Git LFS** (`.gitattributes` introduced in Phase 2).
- **Branching Model:** `main` (verified milestone tags `v0.1-phase1`, etc.) → `develop` → short-lived feature branches (`feat/phase2-glassline-blockout`).
- **Automated Quality Checks (CI-ready scripts):**
  - Asset naming convention validator (`Scripts/validate_naming.py`).
  - Orphaned reference & missing LOD/collision detector.
  - Android shader instruction count ceiling alerts.
  - JSON/DataTable schema validator (`python3` runnable immediately in this VM!).
- **Crash & Telemetry (Local Dev):** Unreal CrashReportClient enabled locally; zero invasive spyware/analytics SDKs required for single-player release.

---

## 8. Top Technical Risks & Mitigations

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| **Android OOM / Thermal Throttling in Open World** | High | Critical | Strict `256 m` grid, ASTC 6x6/8x8, zero Nanite/Lumen on mobile, aggressive HLODs, automated thermal step-down, early physical-device testing in Phase 2/11. |
| **Chaos Vehicle Physics Instability on Mobile 30 FPS** | Medium | High | Fixed substepping (`async physics tick`), clamped angular impulses, simple box/capsule body collision, fallback stability torque. |
| **Scope Creep Building Entire 6×6 km City at Once** | High | Critical | Enforce vertical-slice-first rule: finish **Glassline Downtown** fully before expanding to outer districts. |
| **Dual PC/Mobile Material Divergence Doubling Art Effort** | Medium | Medium | Author unified Master Materials with **Quality Switch / Feature Level Switch** nodes (`SM6` vs `ES3_1`) so one material asset serves both platforms. |
| **Save Corruption Across Phase Expansions** | Low | High | Atomic temp-write save pipeline + explicit `SaveSchemaVersion` migrations + unit tests. |
| **Workstation Gap (No UE5 Editor in Cloud VM)** | Certain | Medium | Keep C++, schemas, configs, and scripts clean and editor-import ready; mark all runtime/PIE tests honestly as *Pending UE5 Workstation*. |

---

## 9. Definition of Done (Per System)
A feature is only marked **COMPLETE** when:
1. Implementation exists cleanly in its designated module with no circular dependencies.
2. Both PC and Android fallback paths are configured (even if untested on hardware until Phase 11, clearly flagged).
3. Public classes, structs, and DataAssets are documented.
4. Automated schema/unit tests or manual PIE test cases are recorded honestly with pass/fail status.
5. Git commit created with clean diff and prior working features preserved.
