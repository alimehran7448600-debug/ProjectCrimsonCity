# Project Crimson City — Asset Production List & Standards

**Document Version:** 1.0 (Phase 1 Draft — Pending Approval)  
**Purpose:** Master inventory, naming standards, poly/texture budgets, collision rules, and cross-platform asset guidelines for Phases 2–10.

---

## 1. Strict Naming Conventions (Enforced by `CrimsonEditor` / `validate_naming.py`)

| Asset Type | Prefix | Example | Rules |
|---|---|---|---|
| Static Mesh | `SM_` | `SM_DT_OfficeBase_01` | Include district code (`DT`, `MQ`, `SM`, `IH`, `AR`, `CC`, `GW`, `AP`, `CB`, `MV`, `GEN`) |
| Skeletal Mesh | `SK_` | `SK_Hero_TomCalder` | Unified humanoid skeleton unless vehicle/prop |
| Physics Asset | `PA_` | `PA_Veh_Sports_Verrano` | Simplified convex primitives only |
| Skeleton | `SKEL_` | `SKEL_CrimsonHuman` | One shared base human skeleton |
| Animation Sequence / Montage | `A_` / `AM_` | `A_Hero_Sprint`, `AM_Combat_Reload9mm` | Prefix + Role + Action |
| Animation Blueprint | `ABP_` | `ABP_CrimsonHero` | Modular linked layers |
| Control Rig | `CR_` | `CR_FootPlacement` | IK & procedural adjustments |
| Master / Instance Material | `M_` / `MI_` | `M_Env_AsphaltWet`, `MI_DT_GlassBlue` | Include `FeatureLevelSwitch` for ES3.1 mobile |
| Texture | `T_` | `T_DT_Brick_D` / `_N` / `_ORM` | Suffixes: `_D` (Albedo), `_N` (Normal), `_ORM` (Occ/Rough/Metal packed!) |
| Blueprint | `BP_` | `BP_Shop_PetroCoil` | Gameplay shell only; core math in C++ |
| Data Asset / Table | `DA_` / `DT_` | `DA_Veh_KovakMarlin`, `DT_Weapons` | Source of truth for balancing |
| Input Action / Context | `IA_` / `IMC_` | `IA_Move`, `IMC_OnFoot` | Enhanced Input System |
| Behavior Tree / StateTree | `BT_` / `ST_` | `BT_Police_Pursuit` | Paired with `BB_` blackboard |
| Niagara VFX | `NS_` | `NS_Weather_RainLocal` | Mobile-safe emitter LODs required |
| MetaSound / Sound Wave | `MS_` / `SW_` | `MS_Engine_V6`, `SW_SFX_DoorWood` | Mono for 3D spatialized sounds! |
| Widget Blueprint | `WBP_` | `WBP_HUD_MobileTouch` | CommonUI base classes |
| Hair Groom (PC) | `GR_` | `GR_TomHair_Short` | Always paired with `SM_*_HairCards` for Android |

---

## 2. Polycount & Texture Budgets (PC vs. Android)

| Category | PC LOD0 (Nanite / Hero) | Android Mobile Target (LOD0 / Max) | Texture Budget (PC / Android) | Collision Standard |
|---|---|---|---|---|
| **Hero Protagonist (Tom)** | `45k–65k tris` (face+body+clothes) | `18k–26k tris` (+ Hair Cards) | 4K / 1K–2K ASTC | Capsule + ragdoll `PA_` |
| **Named Supporting NPCs** | `30k–45k tris` | `12k–18k tris` | 2K / 1K ASTC | Capsule + ragdoll `PA_` |
| **Civilian / Police NPCs** | `15k–25k tris` | `6k–10k tris` (LOD2: `1.5k`) | 1K–2K / 512–1K | Capsule |
| **Player / Hero Vehicles** | `80k–130k tris` (with interior) | `22k–38k tris` (LOD2: `6k`) | 2K–4K / 1K | Multi-convex box chassis |
| **Traffic / Parked Vehicles** | `25k–45k tris` | `8k–14k tris` (LOD2: `2.5k`) | 1K / 512 | Single-box hull |
| **Modular Building Block** | `1k–15k tris` (Nanite trim) | `400–3k tris` | 2K trim sheet / 1K | `UCX_` box/planes only |
| **Street Props (Bench, Bin, Lamp)** | `400–3k tris` | `150–800 tris` | 1K Atlas / 512 | Simple box/cylinder |
| **Trees (Redwood / Oak / Palm)** | `8k–25k tris` (masked) | `1.5k–4k tris` (LOD3 billboard) | 2K / 512–1K | Trunk capsule only |
| **Weapons (Hero View)** | `10k–22k tris` | `4k–8k tris` | 2K / 512–1K | None (attached/pickup box) |

> **ORM Texture Packing Rule:** Always pack `R = Ambient Occlusion`, `G = Roughness`, `B = Metallic` into one linear `_ORM` texture to cut VRAM usage and texture sampler count by 33% on Android GPUs.

---

## 3. Master Asset Inventory

### 3.1 Environment & Architecture Kits
1. **KIT-01 Downtown Modern (`DT`):** 24 modular wall/window/corner/lobby/roof pieces, glass curtain wall shader (parallax interior), rooftop AC/helipad units, transit skyway spans, underground parking ramps/pillars/signs. *(Priority: Phase 2)*
2. **KIT-02 Saltmarket Commercial (`SM`):** 18 brick retail facades, corrugated awnings, neon/LED storefront signs (configurable emissive text), outdoor market stalls, Hector's garage bay props. *(Priority: Phase 2)*
3. **KIT-03 Road & Highway Kit (`GEN`):** 6 road cross-sections (spline meshes), intersections (T, 4-way, Y-merge), crosswalk decals, curbs, concrete viaduct pillars, **Sable Suspension Bridge** hero modular towers/cables, guardrails, road signs, traffic signal gantries. *(Priority: Phase 2)*
4. **KIT-04 Meridian Financial (`MQ`):** 14 limestone/granite podium pieces, brass colonnades, twin skyscraper spire crowns, Reserve Bank vault blast door + server racks. *(Priority: Expansion 1)*
5. **KIT-05 Industrial & Seaport (`IH`):** 20 corrugated metal siding pieces, **cargo gantry crane**, shipping containers (`20ft`/`40ft` tintable), oil silos, wooden pier pilings, rope bollards, rusty **Pier 14 sluice gate & subsea hatch**. *(Priority: Expansion 1)*
6. **KIT-06 Residential & Luxury (`AR` / `CC`):** 16 townhouse/apartment facades, porch/fire-escape add-ons, cantilevered concrete villa modules, pool water basin, privacy hedges. *(Priority: Expansion 2)*
7. **KIT-07 Airport (`AP`):** Terminal curved truss roof, ATC control tower, hangar bay door, jetway bridge, tarmac marking decals, radar dish. *(Priority: Expansion 3)*
8. **KIT-08 Nature & Terrain (`GW` / `CB` / `MV`):** Coastal cliff basalt rocks (6 variants), sand dune grass, boardwalk planks, lifeguard tower, 4 redwood/fir tree variants, 3 oak/street tree variants, ferns/shrubs, asphalt crack/puddle/oil decals. *(Priority: Phase 2 baseline + Expansion 2–3)*
9. **KIT-09 Civic Interiors (Tier A/B):** *Solstice Mall* atrium/stores, *St. Halcyon* ER bay/archive room, *VPD Central* lobby/holding cells, *PetroCoil* station canopy/mart, *Velvet Ash* club stage/bar, *Red Lantern* diner booths, Safe House studio/townhouse kits.

### 3.2 Characters & Wardrobes
- **10 Unique Named Heroes:** Tom Calder (`Default`, `Wet/Storm`, `Heist Suit`, `Swim/Dive`), Nadia Okafor, Hector Alvarez, Det. Linnea Sato, Devon Kestrel, Dr. Samir Haddad, Elena Vasic, Victor Halvorsen, Rhea Kowalski, and Capt. Marcus Greer.
- **6 Modular Civilian Bases** + 24 swappable tops/bottoms/hats/bags + material tint tables.
- **10 Faction Uniform Kits:** VPD Patrol, VPD Traffic, VPD Detective, VPD SWAT, Aegis Guard, Aegis Breacher, Aegis Recon, Dockworker, Hospital Staff, Airport Crew.
- **Core Animation Set (~140 clips MVP):** Locomotion (idle, walk/jog/sprint 8-way, turn-in-place, stop), Crouch, Jump/Fall/Land/Roll, Vault/Climb/Ladder, Swim (idle/stroke/dive), Cover (enter/peek/blind-fire), Combat (aim/fire/recoil/reload per class + 12 melee strikes/dodges/takedowns), Vehicle (enter/exit L/R, steer, shift, crash), Interactions (door, talk, pick up, inspect camera, phone hold).

### 3.3 Vehicles (12 Classes — Phase 4 Starts with Sports Car + Motorcycle + Sedan + Patrol)
| Class | Fictional Vehicle Name(s) | Phase Priority |
|---|---|---|
| Sedan (Starter/Traffic) | **1998 Kovak Marlin**, *Brampton Civic 4D*, *Sovereign Touring* | Phase 4 (Core) |
| Sports Car | **Verrano GT-4**, *Kuroda S8* | Phase 4 (Core) |
| Supercar | **Solstice V12**, *Aurelia Apex* | Phase 9 (Dealership) |
| SUV / Tactical | *Ironwood Hauler*, *Aegis Enforcer SUV* | Phase 4/6 |
| Pickup Truck | *Caldera Workhorse F2* | Phase 4 |
| Motorcycle | **Kestrel R-Spec** (Sport), *Duskline Cruiser* | Phase 4 (Core) |
| Bus | *Valenport Transit CityBus* | Phase 5 (Traffic) |
| Commercial Truck | *Freightmaster 6x4 Semi + Trailer*, *Box Van* | Phase 5 (Traffic) |
| Police Vehicles | *VPD Interceptor Sedan*, *VPD Tactical SUV* | Phase 6 |
| Boats | *Harbor RIB-7*, *Trawler 32*, *VPD Patrol Cutter* | Phase 4/6/8 |
| Helicopters | *VPD Skyhawk Surveillance*, *Executive Bell-style Twin* | Phase 6/9 |
| Fixed-Wing Aircraft | *Seabird Prop-2 (Light Coastal Plane)* | Phase 9/10 |

### 3.4 Weapons & Gadgets (Modular Combat Inventory)
- **Sidearms:** Compact 9mm (`Kovak P9`), Heavy .45 Tactical, Silenced 9mm Upgrade.
- **SMG / PDW:** *Harbor MP-X* (compact, foldable stock).
- **Shotgun:** *12G Breacher Pump* (VPD/industrial).
- **Rifles:** *Carbine M4-C* (semi/auto, trunk-stowed), *Bolt Marksman Rifle* (heist recon).
- **Melee:** Fists/Brawl, Crowbar/Wrench (multi-use tool + melee), Tactical Baton.
- **Throwables / Utility:** Smoke Canister, Flashbang, Distraction Bolt, Evidence Camera/Scanner, Signal Jammer, Medkit / Trauma Kit, Spare Armor Plate.

### 3.5 VFX (`Niagara`), Lighting & UI Assets
- **Weather & Env VFX:** Local rain ring (`NS_Weather_RainLocal`), roof drip lines, lightning flash + thunder trigger, coastal fog drift cards, tire water spray, ocean bow wake, bonfire/barrel smoke.
- **Combat & Vehicle VFX:** Muzzle flashes, tracers, asphalt/metal/glass/blood hit impacts (scaled gracefully), tire skid smoke, radiator steam/fire, headlight volumetric cones (PC only; fake alpha cone on Android!).
- **UI Asset Set:** Vector SVG/high-DPI icons (weapons, map POIs, TideOS app tiles, wanted stars, mobile touch controls with press states, colorblind symbol indicators).

### 3.6 Audio Production List
- **Foley:** 6 surface footsteps (Asphalt, Wet, Concrete, Gravel, Sand, Metal), cloth rustle, climbing/vault grunts, swim splashes, door squeaks/locks, rain-on-umbrella/roof/car-windshield layers.
- **Vehicles:** 4 engine synthesis templates via MetaSound (I4, V6/V8, Motorcycle High-RPM, Heavy Diesel + Helicopter Rotor + Boat Outboard), tire screech, ABS chirp, crash crunch tiers, dual-tone VPD siren + foghorn.
- **Weapons:** Suppressed vs loud gunfire tails (outdoor open-air reverb vs urban alley slapback vs indoor garage reverb!).
- **Voice Over (VO):** Scripted story beats for 10 main characters (+ Mateo Calder audio logs) + modular civilian bark packs (greeting, panic, phone 911, bump apology) + VPD dispatch callouts + *Night Tide 104.3* radio segments.
- **Music:** Interactive multi-stem noir score (*Explore*, *Mystery*, *Stealth*, *Pursuit*, *Storm Finale*) + licensed/original royalty-free tracks for 4 radio stations.

---

## 4. Asset Dependency Matrix & Outsourcing/Generation Strategy

```
[SKEL_CrimsonHuman] ──► [ABP_CrimsonHero] ──► [All Hero/NPC/Police Meshes]
[M_Master_Env_PBR]  ──► [FeatureLevelSwitch ES3.1] ──► [All Modular Building Kits]
[PM_PhysicalMats]   ──► [Road Splines + Tire Curves + Footstep Audio]
[DA_VehicleSpec]    ──► [Chaos Vehicle Base + Garage UI + Dealership Prices]
[DT_Weapons]        ──► [Combat Module + Shop Economy + Loot Tables]
```

**Originality & Licensing Rule (Rule 4):** Zero copyrighted rips, brand trademarks, or real car badges. Every asset is authored originally in Blender/MetaHuman/Substance/UE5 or sourced strictly from verified royalty-free commercial-safe libraries (e.g., Quixel Megascans under UE license — note: always track attribution/licenses in `Docs/Asset_Licenses.md`).
