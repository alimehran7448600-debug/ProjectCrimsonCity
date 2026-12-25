#!/usr/bin/env python3
"""Static validation suite for Project Crimson City — Phase 1 deliverables."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_DELIVERABLES = [
    "README.md",
    ".gitignore",
    "Docs/Phase1/01_Game_Design_Document.md",
    "Docs/Phase1/02_Technical_Design_Document.md",
    "Docs/Phase1/03_Character_Profiles.md",
    "Docs/Phase1/04_Story_Outline.md",
    "Docs/Phase1/05_World_Design_Document.md",
    "Docs/Phase1/06_Asset_Production_List.md",
]

REQUIRED_WORLD_ITEMS = [
    "modern downtown",
    "financial district",
    "residential neighborhoods",
    "luxury housing",
    "industrial district",
    "commercial district",
    "airport",
    "seaport",
    "beaches",
    "mountain roads",
    "forest areas",
    "highway network",
    "underground parking",
    "shopping centers",
    "hospitals",
    "police stations",
    "hotels",
    "restaurants",
    "nightclubs",
    "gas stations",
]

REQUIRED_VEHICLE_CLASSES = [
    "sports car",
    "supercar",
    "suv",
    "sedan",
    "pickup truck",
    "motorcycle",
    "bus",
    "commercial truck",
    "police vehicles",
    "boats",
    "helicopters",
    "aircraft",
]

REQUIRED_PC_ANDROID_SECTIONS = [
    "nanite",
    "lumen",
    "virtual shadow maps",
    "cascaded shadow maps",
    "astc",
    "world partition",
    "hlod",
    "thermal",
    "deviceprofiles",
]

def main() -> int:
    errors = []
    warnings = []

    print("=== Project Crimson City: Phase 1 Validation ===")

    # 1. File existence & size
    total_words = 0
    for rel in REQUIRED_DELIVERABLES:
        p = ROOT / rel
        if not p.exists():
            errors.append(f"Missing required file: {rel}")
            continue
        text = p.read_text(encoding="utf-8")
        words = len(text.split())
        total_words += words
        print(f"[OK] {rel} ({words} words, {len(text.splitlines())} lines)")
        if words < 50:
            warnings.append(f"File seems unusually short: {rel} ({words} words)")

    # 2. Internal markdown links in README.md
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for label, target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", readme):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        resolved = ROOT / target
        if not resolved.exists():
            errors.append(f"Broken README link: [{label}]({target})")
        else:
            print(f"[OK] Link valid: {target}")

    # 3. World coverage
    world_doc = (ROOT / "Docs/Phase1/05_World_Design_Document.md").read_text(encoding="utf-8").lower()
    for item in REQUIRED_WORLD_ITEMS:
        if item not in world_doc:
            errors.append(f"World Design missing required element: '{item}'")
    print(f"[OK] Checked {len(REQUIRED_WORLD_ITEMS)} required city/district/civic elements")

    # 4. Vehicle classes coverage
    asset_doc = (ROOT / "Docs/Phase1/06_Asset_Production_List.md").read_text(encoding="utf-8").lower()
    for vc in REQUIRED_VEHICLE_CLASSES:
        if vc not in asset_doc:
            errors.append(f"Asset List missing vehicle class: '{vc}'")
    print(f"[OK] Checked {len(REQUIRED_VEHICLE_CLASSES)} required vehicle classes")

    # 5. TDD PC/Android parity terms
    tdd_doc = (ROOT / "Docs/Phase1/02_Technical_Design_Document.md").read_text(encoding="utf-8").lower()
    for term in REQUIRED_PC_ANDROID_SECTIONS:
        if term not in tdd_doc:
            errors.append(f"TDD missing technical requirement term: '{term}'")
    print(f"[OK] Checked {len(REQUIRED_PC_ANDROID_SECTIONS)} required PC/Android technical topics")

    # 6. Five playable missions documented in Story Outline
    story_doc = (ROOT / "Docs/Phase1/04_Story_Outline.md").read_text(encoding="utf-8")
    for i in range(1, 6):
        if f"### Mission {i}:" not in story_doc:
            errors.append(f"Story Outline missing detailed Mission {i}")
    print("[OK] Checked Missions 1-5 detailed specifications")

    # 7. Check for leftover TODO/TBD placeholders
    for rel in REQUIRED_DELIVERABLES:
        p = ROOT / rel
        if p.exists():
            content = p.read_text(encoding="utf-8")
            for idx, line in enumerate(content.splitlines(), 1):
                if re.search(r"\b(TODO|TBD|FIXME|LOREM IPSUM)\b", line, re.IGNORECASE):
                    warnings.append(f"Placeholder marker in {rel}:{idx}: {line.strip()[:80]}")

    print(f"\nTotal words across Phase 1 package: {total_words}")
    for w in warnings:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[FAIL] {e}")

    if errors:
        print(f"\nRESULT: FAILED ({len(errors)} error(s))")
        return 1

    print(f"\nRESULT: PASSED (0 errors, {len(warnings)} warning(s))")
    return 0

if __name__ == "__main__":
    sys.exit(main())
