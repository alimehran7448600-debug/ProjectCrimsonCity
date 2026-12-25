# Project Crimson City — Game Design Document (GDD)

**Document Version:** 1.0 (Phase 1 Draft — Pending Approval)  
**Working Title:** *Crimson City* (*Salt & Iron*)  
**Platform Targets:** PC (Windows 64-bit, DX12) | Android (ARM64, Vulkan / ES3.1 fallback)  
**Mode:** Single-Player Open-World Action-Adventure / Crime Mystery  
**Estimated Target Rating:** Mature (M / PEGI 18) — realistic crime drama, violence, mature themes  
**Core Playtime Target:** 20–25 hrs main story | 45–60 hrs completionist  

---

## 1. Executive Summary & Branding

### 1.1 High Concept
*Crimson City* is a grounded, photorealistic single-player open-world crime mystery set in **Valenport** — a sprawling, fictional coastal metropolis defined by iron-red sea cliffs, rust-stained industrial docks, glass financial towers, and dense rain-slicked neighborhoods.

Four years after a catastrophic harbor warehouse fire killed his younger brother Mateo and painted him as the arsonist, former maritime salvage diver **Tomas "Tom" Calder** returns to Valenport to settle Mateo's estate. Instead, he uncovers a buried conspiracy tying shipping privatization, municipal floodwall bonds, and a bought police command directly to **Halvorsen Maritime Holdings**. To clear his brother's name and stop a deliberate infrastructure disaster, Tom must navigate Valenport's underground racing circuits, freight yards, crooked precincts, and penthouse boardrooms — using driving, stealth, investigation, social leverage, and lethal force only when cornered.

### 1.2 Title & Brand Identity
- **Title:** **CRIMSON CITY**
- **Subtitle (optional campaign banner):** *Salt & Iron*
- **Tagline:** *"Where the tide forgets, the harbor remembers."*
- **Visual Identity:**
  - **Signature Palette:** Oxidized Crimson (`#9E2A2B`), Harbor Slate (`#1E293B`), Wet Asphalt Charcoal (`#12151A`), Sodium-Vapor Amber (`#E09F3E`), Seafoam Steel (`#4C6B74`), Fog Alabaster (`#DCE1E7`).
  - **The "Crimson Hour":** Valenport's iconic golden-dusk lighting state when iron-dust sea fog refracts sunset across wet concrete, brick foundries, and glass skyscrapers — giving the game an unmistakable visual signature on both PC (Lumen + volumetric fog) and Android (baked sky LUT + atmospheric gradient cards).
  - **Logo Concept:** Bold condensed sans-serif wordmark (`CRIMSON CITY`) with subtle horizontal tidal-line cut across the lower third; metallic brushed finish with oxidized rust edge bleed.
  - **UI Aesthetic:** Minimalist diegetic-inspired maritime industrial HUD — crisp tabular numerals, dark translucent smoked-glass panels, thin amber/crimson state accents, high-contrast legibility on both 27" monitors and 6.1" phone screens.

### 1.3 Design Pillars
1. **Grounded Coastal Realism:** Every street, vehicle, weapon, and character behaves with believable weight and consequence. No cartoon physics, no invincible bullet-sponge heroes, no empty neon backdrops.
2. **Mystery Drives Action:** Unlike pure sandbox chaos games, Valenport rewards observation — reading shipping manifests, tailing unmarked sedans, photographing dock handoffs, and choosing how loudly or quietly to crack a problem.
3. **One City, Two Tiers — Same Soul:** PC gets full photorealistic fidelity (Nanite, Lumen, dense crowds, heavy rain physics). Android runs the *same city layout, story, vehicles, and progression* with intelligently scaled geometry, lighting, traffic density, and ergonomic touch controls.
4. **Living Economy & Escalating Consequence:** Money buys tools, vehicles, safe houses, and disguises — not arbitrary power bars. Noise, witnesses, and physical evidence govern police response.
5. **Modular Expansion:** Every system (districts, vehicles, missions, shops, weapons, AI schedules) is data-driven so future DLC districts, vehicles, or storylines plug in without refactoring core code.

### 1.4 Tone & Differentiators
- **Tone:** Tense, melancholic, tactile noir-thriller balanced with warm human loyalty and exhilarating coastal speed. Think realistic harbor crime drama mixed with high-craft driving physics.
- **Unique Selling Points:**
  - **Evidence & Witness-Driven Wanted System:** Leaving a witness or a license plate triggers targeted *Investigation* before full *Pursuit*. Changing vehicles, dumping hot plates at Hector's garage, or wiping CCTV alters the chase dynamically.
  - **Maritime + Terrestrial + Aerial Sandbox:** Valenport integrates land highways, cliffside switchbacks, deepwater cargo berths, boats, helicopters, and coastal aviation into one seamless map.
  - **Dual-Purpose Safe Houses & Garages:** Properties aren't just respawn points — they store customized vehicles, stash illegal cargo, host mission prep boards, and provide repair/repaint/plate-swap services.
  - **Crimson Storm Cycle:** Dynamic coastal weather actively affects tire grip, visibility, acoustic masking (rain muffles footsteps), and mission opportunities.

---

## 2. Core Gameplay Loop

```
[EXPLORE VALENPORT] ──► [GATHER LEADS / ACTIVITIES / HEIST PREP]
        ▲                              │
        │                              ▼
[UPGRADE GEAR, VEHICLES,    ◄── [EXECUTE MISSION: DRIVE / STEALTH /
 PROPERTIES & CONTACTS]          INVESTIGATE / COMBAT / ESCAPE]
        ▲                              │
        └────── [MANAGE HEAT, MONEY, REPUTATION & CONSEQUENCES] ◄─┘
```

### 2.1 Micro Loop (30 sec – 5 min)
- Read traffic/crowd/patrol rhythm → choose route or entry vector → execute action (drive, sneak, interrogate, hack junction box, shoot/melee, tow/steal) → respond to witness/police escalation → secure payout or clue → reset heat.

### 2.2 Macro Loop (30 min – 3 hrs)
- Progress Act story beat → unlock district contact/safe house/garage bay → run side contracts (races, salvage dives, freight intercepts, bounty/evidence runs) to fund better tires, armored chassis, silenced sidearms, or bribes → tackle multi-stage heist/infiltration set-piece.

---

## 3. Core Gameplay Mechanics

### 3.1 On-Foot Traversal & Interaction
- **Movement States:** Idle, Walk, Jog, Sprint (stamina-gated), Crouch (stealth profile), Swim (surface + short dive breath bar), Climb/Vault (low fences, ledges, ladders, shipping containers), Fall/Land (height-scaled roll or fall damage).
- **Camera:** Over-the-shoulder third-person default (dynamic FOV shift in sprint/aim/cover); toggleable **First-Person Camera** (head-bob clamped, vehicle cockpit view supported).
- **World Interaction:** Unified context-sensitive prompt system (`Interact` / `Hold` / `Inspect` / `Enter Vehicle` / `Open Door` / `Talk`). Works identically with PC keyboard/mouse, gamepad, and Android touch icons.
- **Evidence Camera / Scanner Mode:** Phone/handheld inspection tool allowing Tom to photograph serial numbers, manifest stickers, CCTV blind spots, and license plates to log mission clues directly into the Case Board.

### 3.2 Realistic Vehicle Mechanics
- **Vehicle Classes (12 supported archetypes):** Sports Cars, Supercars, SUVs, Sedans, Pickup Trucks, Motorcycles, Buses, Commercial Trucks, Police Vehicles, Boats, Helicopters, Fixed-Wing Light Aircraft.
- **Physics Feel:** Chaos Vehicles base (wheeled) + custom buoyancy/thrust controller (boats) + simplified collective/cyclic flight model (helicopters & aircraft with Arcade/Sim assist toggle for mobile).
- **Key Systems:**
  - Class-distinct torque curves, drivetrain (FWD/RWD/AWD), weight transfer, suspension compression, ABS/traction control, manual/auto transmission shifting.
  - Surface friction multipliers: Dry Asphalt (`1.0`), Wet Rain Asphalt (`0.76`), Concrete Dock (`0.95`), Gravel/Forest Track (`0.65`), Sand (`0.52`), Off-road Mud (`0.48`).
  - Localized damage: bumper/panel deformation swap, radiator smoke, flat tires (pulling steering), shattered glass, engine stall on critical hit.
  - Vehicle interiors with working steering wheel, speedometer/tachometer needles, headlights/high-beams/brake lights/sirens/indicators, horn, radio station tuner.
  - Enter/Exit animations (context-aware left/right door or roof drop if blocked).
  - **Garage & Customization:** Paint (matte/metallic/pearl + Valenport grime wear), rims/tires, suspension ride height, engine/turbo/brake tuning, armor plates, tint, license plate swap (clears cold vehicle heat!).

### 3.3 Combat, Stealth & Damage
- **Philosophy:** Crisp, high-stakes, lethal. Two-to-four clean center-mass hits down an unarmored foe; Tom carries limited armor plates and must use cover, angles, and stamina.
- **Weapon Loadout:** Concealed/open slot system — 1 Sidearm, 1 Compact/SMG or Melee Tool, 1 Long Gun (rifle/shotgun, concealed inside vehicle trunk or duffel bag unless drawn!), Throwables (smoke, flashbang, distraction bolt), Utility (crowbar/bolt-cutter, burner phone).
- **Gunplay:** Over-the-shoulder aim + FPS ADS toggle, projectile ray/ballistic hybrid (fast hitscan <25 m, ballistic travel/drop >25 m for rifles), dynamic recoil patterns, muzzle climb, weapon sway, tactical/empty reloads with ammo conservation rules, hit reactions by bone zone (limb stagger, torso flinch, armored spark).
- **Melee Combat:** Light jab/hook, heavy strike, directional dodge/slip, shove/disarm, contextual grapple takedown (stealth rear/corner), block/parry window.
- **Cover System:** Low & high dynamic snap/soft-cover (walls, concrete jersey barriers, car doors), blind-fire vs pop-out aim, corner peek, vault over low cover.
- **Health & Stamina:** Health segmented (3 soft-regen triage bars + manual medkit/trauma kit for full heal). Stamina drives sprint, dodge, climbing, and heavy melee. Injury state visually reflected via limping gait and vignette until treated (or Dr. Haddad visit).
- **Stealth:** Visibility cone + light level + acoustic footprint (rain/thunder masks movement; dry glass/gravel amplifies it). Enemies transition through *Unaware → Curious → Investigating → Alerted/Combat*.

### 3.4 Police, Witness & Wanted System
Rather than instantaneous omniscient cops, Valenport uses a **3-Layer Law Enforcement Model**:

| Layer | Description | Player Counterplay |
|---|---|---|
| **1. Witness & Evidence** | Civilians who see a crime attempt to flee/call 911; CCTV cameras log face/plates; spent casings or stolen registered vehicles link clues. | Intimidate/distract before call completes, cut junction box, wear mask, switch car/plates. |
| **2. Suspicion & Investigation** | Dispatch creates a *last-known area* circle. Patrol units arrive to inspect before escalating. | Blend in, walk away slowly, hide in alley/parking vault, avoid carrying drawn weapon. |
| **3. Active Wanted Levels (1★–5★)** | Escalating pursuit force using shared NPC/Police AI architecture. | Break line of sight, enter underground garage/tunnel, ditch hot car, swap clothes, wait out cooldown. |

**Wanted Level Escalation:**
- **1★ Local Citation:** Foot/cruiser patrol approaches to detain/question. Fines possible for minor infractions.
- **2★ Active Patrol Pursuit:** 2–3 patrol sedans, siren chase, attempts to box/PIT in safe zones.
- **3★ Felony Containment:** 4–6 units, roadblocks on bridges/viaducts, spike strips, tactical shotgun officers.
- **4★ Tactical Response:** Armored SUVs, Harbor Patrol boats (if on water), **Police Surveillance Helicopter** (searchlight + callouts).
- **5★ City Lockdown (Aegis / SWAT):** Heavily coordinated task force, perimeter containment across bridges & airport, lethal authorization.

*Note on Android:* Wanted unit caps scale cleanly via `DeviceProfiles.ini` (e.g., max 14 active entities on Android Mid vs 42 on PC High) while maintaining identical AI state transitions and escape fairness.

### 3.5 AI & Living City Simulation
- **Civilian NPCs:** Full daily schedule slots (commute, work, lunch, shop, socialize, nightlife, sleep) driven by Smart Objects (benches, counters, ATM, cafe tables, bus stops, crosswalks).
- **Threat Reaction:** Hearing gunfire/crashes triggers flee, crouch-cover, phone call, or bystander rubbernecking depending on archetype persona.
- **Traffic AI:** Spline-network lane following, turning signals, lane-change checks, braking for pedestrians/hazards, emergency vehicle pull-over, rush-hour density curve tied to time of day.
- **Crowd Management:** 3-tier simulation LOD (Hero Skeletal AI `<45 m`, Simplified Anim/Avoidance `45–120 m`, Statistical/Despawned `>120 m`) so the city feels alive without wasting CPU.

---

## 4. Mission Structure & Pacing

### 4.1 Mission Archetypes
1. **Main Story Missions (24 planned; First 5 built in Phase 8):** Bespoke cinematic objectives blending driving, stealth, investigation, combat, and narrative reveals.
2. **Multi-Stage Heists (4 major set-pieces):** Prep phase (scout layout, acquire vehicle/uniform/access card, choose Silent vs Loud approach) → Execution → Escape → Laundering/Payout split.
3. **Investigation Cases (8 side chains + main clues):** Forensic photo capture, manifest cross-checking, tailing contacts, wiretap placement.
4. **Street & Coastal Racing (10 tracks):** Nighttime downtown loops, Cinderback touge switchbacks, harbor boat sprints, Glasswater rally.
5. **Salvage & Maritime Contracts (6 recurring):** Recovering sunken crates/evidence off Ironhook berths, towing stalled rigs.
6. **Bounty / Debt / Fixer Jobs:** Short repeatable open-world contracts unlocked via Elena Vasic and Hector Alvarez.

### 4.2 Reusable Mission Framework Requirements
Every mission defines: `MissionID`, `Prerequisites`, `TriggerVolume/Contact`, `Objectives[]` (ordered or parallel), `OptionalChallenges[]` (gold/silver/bronze style mastery), `FailConditions[]`, `CheckpointSnapshots[]`, `CutsceneHooks[]`, `Rewards` (cash, reputation, unlocks, intel), and `SaveStateFlags`.

---

## 5. Living Economy & Progression

### 5.1 Currency & Financial Channels
- **Valenport Dollars (`$`):** Primary spendable currency held in two states:
  - **Cash-on-Hand:** Earned from street jobs, loot, races. Subject to minor risk (hospital/bail deductions if downed/busted — capped, never punishingly wiping progress).
  - **Bank Balance (Meridian First / Harbor Credit Union):** Accessed via ATMs, phone banking app, or branch tellers. Protected from street losses; receives clean heist splits and property passive income.
- **Heat / Dirty Funds:** High-value heist loot must be washed through safe houses, Hector's shop, or Elena's brokerage (10–15% laundering fee, avoidable if owning a legitimate front business!).

### 5.2 Economy Sinks & Sources
| Sources | Expected Payout | Major Sinks | Expected Cost |
|---|---|---|---|
| Minor Street Favors / Collectibles | `$150 – $600` | Clothes / Armor Plates / Ammo | `$40 – $1,200` |
| Towing / Salvage / Races | `$800 – $4,500` | Vehicle Tuning & Repaints | `$500 – $18,000` |
| Fixer / Investigation Contracts | `$2,500 – $8,000` | Dealership Vehicles | `$12,000 – $650,000` |
| Story Missions | `$1,500 – $25,000` | Safe Houses & Front Properties | `$35,000 – $480,000` |
| Major Heists (post-split) | `$60,000 – $320,000` | Weapons / Black-Market Gear / Bribes | `$1,000 – $25,000` |

### 5.3 Character Progression (Grounded Skill Mastery)
No fantasy XP levels. Progression is **action-driven mastery** across 5 practical disciplines (Rank 1–5):
1. **Driving & Handling:** Slightly tighter counter-steer recovery, faster turbo spool management, wider drift control.
2. **Stamina & Conditioning:** Larger sprint/swim lung capacity, faster stamina recovery, reduced fall knockback.
3. **Marksmanship & Steady Hand:** Faster sight acquisition, modestly tighter recoil grouping, quicker reload cadence.
4. **Stealth & Infiltration:** Quieter crouch footsteps, faster lockpick/panel bypass, quicker takedowns.
5. **Streetwise & Contacts:** Better shop discounts, faster heat-clearing favors at Hector's, unlocked black-market parts & towing speed.

### 5.4 Vehicle & Property Progression
- **Starter:** Beat-up 1998 **Kovak Marlin** sedan (Mateo's salvage project stored in Hector's back bay).
- **Mid-Tier:** Modified street coupes (**Verrano GT**, **Kestrel R-Spec** bike), utility pickup, fast harbor RIB boat.
- **High-Tier:** Coastal supercars (**Solstice V12**, **Aurelia Apex**), armored SUV, executive yacht/helicopter access via properties.
- **Properties (6 acquirable Safe Houses / Fronts):** Starting Dockside Studio (story), Saltmarket Garage Bay (vehicle storage + plate swap), Alder Row Townhouse, Glasswater Boathouse (marine dock), Crowncrest Hillside Villa (helipad + 6-car vault), Sovereign Logistics Front (laundering reduction + passive income).

---

## 6. World Activities & Side Content

- **Night Tide Broadcasts / Case Clues:** 30 hidden harbor ledger pages, rusted buoy tags, and audio cassette recordings expanding city lore.
- **Vigilante / Witness Rescues:** Dynamic roadside emergencies, break-ins, stalled boaters, hit-and-run intercepts.
- **Photo Recon Landmarks:** 20 architectural vista points for Nadia's archive (pays cash + unlocks cosmetic apparel).
- **Arcade & Nightlife:** Coastal pool/darts mini-interaction stubs (expandable), diner recovery buffs, nightclub live DJ interiors (*Bassline Foundry*, *Velvet Ash*).
- **Dealership Test Drives & Garage Showcases:** Take cars around the block before purchasing; organize owned fleet inside multi-bay garages.
- **Fuel & Maintenance (Optional Immersion Toggle):** PetroCoil gas stations allow refueling, car wash (washes off mud/blood grime affecting NPC/police comments), and quick-repair. Default toggle: *Fuel Drain Gentle* on PC, *Optional/Infinite* on Android casual preset.

---

## 7. UI/UX, Accessibility & Controls

### 7.1 HUD Philosophy
- Clean, dynamic, auto-fading when out of combat/driving.
- **Core HUD Elements:** Compact rounded-square Minimap (district name, GPS route line, patrol vision cones, elevation arrows), Context Interact prompt, subtle Health/Armor/Stamina arcs (bottom-left), Weapon/Ammo chip + Cash toast (top-right, contextual), Wanted Star indicator (top-right, amber = investigating, crimson pulsing = pursuit).
- **Diegetic In-Game Phone ("TideOS"):** Accessed anytime — Contacts, Case Board/Clues, Banking, Map/Fast-Travel pins (cab/ferry/owned safe houses), Radio control, Vehicle Summon (from owned garages), Settings shortcut.

### 7.2 Cross-Platform Input Architecture (Enhanced Input)
| Action | PC (KBM) | Gamepad | Android Touch |
|---|---|---|---|
| Move / Steer | `WASD` | Left Stick | Left virtual joystick / Tilt/Buttons toggle |
| Camera | Mouse | Right Stick | Drag right screen region |
| Sprint / Boost | `Shift` | `L3` / `A` | Contextual Sprint toggle button |
| Crouch / Handbrake | `C` / `Space` | `B` / `RB` | Dedicated context icon |
| Interact / Enter Car | `E` / `F` | `Y` / `Triangle` | Large floating context prompt |
| Aim / Shoot | `RMB` / `LMB` | `LT` / `RT` | Auto-ADS aim-assist toggle + Fire button |
| Cover / Reload | `Q` / `R` | `RB` / `X` | Dynamic side buttons (size/opacity customizable) |
| Phone / Map | `Tab` / `M` | `D-Pad Up` / `Menu` | Top-corner compact icon |

- **Accessibility:** Full subtitle scaling + speaker color IDs, colorblind HUD palettes (Deuteranopia/Protanopia/Tritanopia), hold-vs-toggle aim/sprint/crouch, camera shake slider, aim-assist strength (controller/touch), arachnophobia-free grounded setting (no non-human monsters).

---

## 8. Audio & Music Direction

- **Ambient Soundscape:** Layered coastal wind, harbor foghorns across the bay, lapping hull creaks, gulls near Glasswater, distant highway drone, AC hums, rain hitting asphalt vs metal roofs vs car windshield interiors.
- **Original Score ("Crimson Pulse"):** Sparse analog-synth noir pulses mixed with muted cello, upright bass, and brushed percussion — shifts dynamically across *Explore*, *Investigation*, *Stealth Tension*, *Pursuit*, and *Combat*.
- **In-Car Radio (4 fictional stations planned):**
  1. *Night Tide 104.3* — Talk radio hosted by Nadia Okafor reacting dynamically to story milestones + downtempo noir beats.
  2. *Iron & Static 91.7* — Coastal post-punk, garage rock, industrial grooves.
  3. *Meridian Drift 98.5* — Synthwave, electro, driving night-highway cuts.
  4. *Saltwater Classics 88.1* — Harbor jazz, soul, blues, acoustic ballads.
- **Spatialization:** Full attenuation + interior occlusion low-pass filters (sound muffles realistically inside cars, tunnels, underground garages, and storefronts).

---

## 9. 12-Phase Master Development Schedule & Milestone Gates

*Note: Durations represent realistic solo-plus-AI-assisted / small-team milestone pacing assuming a proper UE5 workstation is available after Phase 1.*

| Phase | Milestone Name | Primary Deliverables | Exit Gate Criteria |
|---|---|---|---|
| **1** | **Complete Game Design** *(Current)* | GDD, TDD, Characters, Story, World Design, Asset List | User approval of core vision, scope, and UE5 PC/Android technical plan. |
| **2** | **Open-World City Development** | Valenport blockout map, road spline network, **Glassline Downtown** vertical slice, World Partition & HLOD setup | Player camera/pawn navigates 1 playable district smoothly at target frame rate on PC + Mobile preview. |
| **3** | **Main Character Development** | Tom Calder skeletal mesh/rig, ABP (locomotion/IK/swim/climb/vault), 3P+1P controller, interaction | Zero animation popping; responsive controls + touch prototype. |
| **4** | **Realistic Vehicle System** | Chaos base framework, Sports Car, Motorcycle, Boat/Heli stubs, entry/exit, damage, traffic spline AI | Drive/drift/crash/repair/enter/exit verified with zero physics explosions. |
| **5** | **NPC & World AI** | Pedestrian Behavior Trees, Perception, Smart Objects, crowd LOD, schedules, dialogue hooks | 50+ PC / 16+ Android NPCs run stably with obstacle avoidance & danger reactions. |
| **6** | **Police & Wanted System** | Witness/evidence layer, Wanted 1★–5★ escalation, pursuit/search/escape AI, police cars & heli | Clean transition through all 6 AI states and verified cooldown escape loop. |
| **7** | **Combat & Interaction** | Weapon framework, ballistics/recoil, melee, dodge, cover, health/stamina, combat AI tests | Complete gunfight/melee/stealth test arena with hit feedback & reload rules. |
| **8** | **Story & Mission System** | Reusable mission framework, dialogue & cutscene system, **first 5 playable missions**, UI tracker | Missions 1–5 playable start-to-finish with checkpoints & save-state persistence. |
| **9** | **Open-World Interaction** | Economy/bank, shops, dealerships, garages, property buying, collectibles, racing events | Full purchase/save/reload/laundering loop verified with zero dupes. |
| **10** | **Graphics, Weather & Audio** | PC Lumen/Nanite polish, dynamic weather/wet roads, day/night cycle, spatial audio & radio | Seamless weather + time transitions; properly mixed spatial audio. |
| **11** | **PC & Android Optimization** | PC presets (Low–Ultra), Android presets (Low–High), mobile touch UI, memory/thermal profiling | Target FPS & RAM budgets hit on actual PC GPU & physical Android devices. |
| **12** | **Testing & Release** | Full regression QA, crash/leak fixes, Windows build, Android APK/AAB, release docs | Zero P0/P1 bugs; signed packaged builds verified in clean install tests. |

---

## 10. Open Design Decisions for Phase 1 Approval

Before advancing to Phase 2, please confirm or adjust:
1. **Engine Version Pin:** Confirm **UE 5.5** (or prefer **UE 5.4 LTS** for maximum mobile plugin stability).
2. **Default Tone & Rating:** Grounded Mature crime mystery (approved) vs softer Teen-rated presentation.
3. **First Playable District Scope:** Start with **Glassline Downtown + edge of Saltmarket Harbor** (`~0.8 km × 0.8 km` playable slice) before expanding to the full `6 km × 6 km` Valenport map.
4. **Protagonist & Title:** Approve **Crimson City** / **Valenport** / **Tomas "Tom" Calder**.
5. **Development Execution Path:** Since this cloud VM lacks UE5 Editor/GPU/Android SDK, confirm whether Phase 2 should author **UE5 C++ modules, configs, DataTable schemas, Python editor generation scripts, and reproducible blueprints/specs** ready to open in a local UE5 workstation (plus optional browser/Canvas layout visualizers if desired for map planning).
