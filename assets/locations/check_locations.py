#!/usr/bin/env python3
"""
Harwick Location Art Checklist Sync & Auditor

Compares your local checklist (harwick_location_checklist.md) against the actual
files in assets/locations/, flags missing/mismatched/untracked files, optionally
syncs [x]/[ ] checkboxes to match disk, and prints a ready-to-paste batch list
for your next image-generation chat.

Zero external dependencies (Python 3.8+ standard library only).

Usage examples:
  python check_locations.py
  python check_locations.py --sync
  python check_locations.py --batch 10 --section "East Apartments"
  python check_locations.py --assets-dir p6/assets/locations --checklist harwick_location_checklist.md
"""

import argparse
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple


# Matches markdown checklist lines like:
#   - [ ] Key_Name
#   - [x] **Key_Name** (optional note)
#   * [ ] `Key_Name` · description
CHECKBOX_RE = re.compile(
    r"^(?P<prefix>\s*[-*]\s*\[)(?P<mark>[ xX])(?P<mid>\]\s*)"
    r"(?P<wrap>[*`]*)(?P<key>[A-Za-z0-9_\\-]+)(?P<endwrap>[*`]*)(?P<rest>.*)$"
)

# Matches markdown table rows with a checkbox column, e.g.:
#   | [ ] | Christy_Apartment | ... |
#   | Christy_Apartment | [x] | ... |
TABLE_CHECKBOX_FIRST_RE = re.compile(
    r"^(?P<prefix>\s*\|\s*\[)(?P<mark>[ xX])(?P<mid>\]\s*\|\s*)"
    r"(?P<wrap>[*`]*)(?P<key>[A-Za-z0-9_\\-]+)(?P<endwrap>[*`]*)(?P<rest>\s*\|.*)$"
)

# Matches markdown headings to track which section each key belongs to
HEADING_RE = re.compile(r"^\s*#{1,6}\s+(?P<title>.+?)\s*$")


def unescape_key(raw: str) -> str:
    """Convert Google-Docs-escaped underscores like North\_Hall -> North_Hall."""
    return raw.replace(r"\_", "_").strip()


def match_checklist_line(body: str):
    """Return (regex_match, pattern_type) if line is a checklist item, else (None, None)."""
    m = CHECKBOX_RE.match(body)
    if m:
        return m, "bullet"
    m = TABLE_CHECKBOX_FIRST_RE.match(body)
    if m:
        return m, "table"
    return None, None


def parse_checklist(checklist_path: Path) -> Tuple[List[str], List[dict]]:
    """
    Parse a Markdown checklist file.
    Returns (original_lines, entries) where each entry is a dict with:
      line_idx, key, checked, section
    """
    text = checklist_path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    entries: List[dict] = []
    current_section = "General"

    for idx, line in enumerate(lines):
        h_match = HEADING_RE.match(line)
        if h_match:
            current_section = h_match.group("title").strip()
            continue

        m, _ = match_checklist_line(line.rstrip("\r\n"))
        if m:
            key = unescape_key(m.group("key"))
            entries.append(
                {
                    "line_idx": idx,
                    "key": key,
                    "checked": m.group("mark").lower() == "x",
                    "section": current_section,
                }
            )

    return lines, entries


def scan_assets(assets_dir: Path) -> Tuple[Dict[str, str], Dict[str, List[str]]]:
    """
    Scan assets_dir using os.listdir() so exact filenames/casing are preserved
    even on case-insensitive filesystems (Windows/macOS).

    Returns:
      jpg_exact: {stem: exact_filename} for .jpg files
      other_exts: {stem_lower: [exact_filename, ...]} for non-.jpg image files
    """
    jpg_exact: Dict[str, str] = {}
    other_exts: Dict[str, List[str]] = {}
    image_exts = {".jpeg", ".png", ".webp", ".gif", ".bmp", ".tiff"}

    if not assets_dir.exists():
        return jpg_exact, other_exts

    for name in sorted(os.listdir(assets_dir)):
        full = assets_dir / name
        if not full.is_file():
            continue
        p = Path(name)
        ext_lower = p.suffix.lower()
        if ext_lower == ".jpg":
            jpg_exact[p.stem] = name
        elif ext_lower in image_exts:
            other_exts.setdefault(p.stem.lower(), []).append(name)

    return jpg_exact, other_exts


def sync_checklist_file(
    checklist_path: Path, lines: List[str], entries: List[dict], jpg_exact: Dict[str, str]
) -> int:
    """Update [ ] / [x] marks in-place based on exact .jpg presence on disk."""
    changes = 0
    new_lines = list(lines)

    for entry in entries:
        idx = entry["line_idx"]
        key = entry["key"]
        exists_on_disk = key in jpg_exact
        desired_mark = "x" if exists_on_disk else " "

        raw_line = new_lines[idx]
        if raw_line.endswith("\r\n"):
            ending = "\r\n"
        elif raw_line.endswith("\n"):
            ending = "\n"
        else:
            ending = ""
        body = raw_line.rstrip("\r\n")

        m, _ = match_checklist_line(body)
        if not m:
            continue

        current_mark = m.group("mark").lower()
        if current_mark != desired_mark:
            updated = (
                f"{m.group('prefix')}{desired_mark}{m.group('mid')}"
                f"{m.group('wrap')}{m.group('key')}{m.group('endwrap')}{m.group('rest')}{ending}"
            )
            new_lines[idx] = updated
            changes += 1

    if changes > 0:
        checklist_path.write_text("".join(new_lines), encoding="utf-8")

    return changes


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compare harwick_location_checklist.md against assets/locations/*.jpg"
    )
    parser.add_argument(
        "--checklist",
        type=Path,
        default=Path("harwick_location_checklist.md"),
        help="Path to the local Markdown checklist (default: harwick_location_checklist.md)",
    )
    parser.add_argument(
        "--assets-dir",
        type=Path,
        default=Path("assets/locations"),
        help="Path to the folder containing location .jpg files (default: assets/locations)",
    )
    parser.add_argument(
        "--sync",
        action="store_true",
        help="Update [x]/[ ] checkboxes in the checklist file to match assets/locations/",
    )
    parser.add_argument(
        "--batch",
        type=int,
        default=10,
        help="Number of missing keys to include in the next-batch prompt block (default: 10)",
    )
    parser.add_argument(
        "--section",
        type=str,
        default=None,
        help="Optional case-insensitive substring filter for section names (e.g. 'East Apartments')",
    )
    parser.add_argument(
        "--missing-only",
        action="store_true",
        help="Print only the missing keys, one per line (useful for piping)",
    )
    args = parser.parse_args()

    if not args.checklist.exists():
        print(f"Error: Checklist file not found: {args.checklist}", file=sys.stderr)
        return 1

    if not args.assets_dir.exists():
        print(
            f"Warning: Assets directory not found: {args.assets_dir} "
            "(treating all checklist keys as missing).",
            file=sys.stderr,
        )

    lines, entries = parse_checklist(args.checklist)
    if not entries:
        print(
            f"Error: No Markdown checkboxes (- [ ] Key / - [x] Key) found in {args.checklist}",
            file=sys.stderr,
        )
        return 1

    jpg_exact, other_exts = scan_assets(args.assets_dir)
    jpg_lower_map: Dict[str, str] = {stem.lower(): fname for stem, fname in jpg_exact.items()}

    # Track duplicates in checklist
    seen_keys: Dict[str, List[str]] = {}
    for e in entries:
        seen_keys.setdefault(e["key"], []).append(e["section"])
    duplicate_keys = {k: secs for k, secs in seen_keys.items() if len(secs) > 1}

    # Optional section filter for display/batching
    filtered_entries = entries
    if args.section:
        needle = args.section.lower()
        filtered_entries = [e for e in entries if needle in e["section"].lower()]

    found: List[dict] = []
    missing: List[dict] = []
    case_mismatches: List[Tuple[str, str]] = []
    wrong_ext: List[Tuple[str, List[str]]] = []
    checklist_drift: List[Tuple[str, str]] = []

    seen_in_filtered = set()
    for e in filtered_entries:
        key = e["key"]
        if key in seen_in_filtered:
            continue
        seen_in_filtered.add(key)

        if key in jpg_exact:
            found.append(e)
            if not e["checked"]:
                checklist_drift.append((key, "exists on disk but unchecked [ ] in checklist"))
        else:
            missing.append(e)
            if e["checked"]:
                checklist_drift.append((key, "checked [x] in checklist but missing on disk"))
            if key.lower() in jpg_lower_map:
                case_mismatches.append((key, jpg_lower_map[key.lower()]))
            elif key.lower() in other_exts:
                wrong_ext.append((key, other_exts[key.lower()]))

    all_checklist_keys = {e["key"] for e in entries}
    untracked_jpgs = sorted(
        fname for stem, fname in jpg_exact.items() if stem not in all_checklist_keys
    )

    if args.sync:
        changes = sync_checklist_file(args.checklist, lines, entries, jpg_exact)
    else:
        changes = 0

    if args.missing_only:
        for e in missing:
            print(e["key"])
        return 0

    total = len(found) + len(missing)
    pct = (len(found) / total * 100.0) if total else 0.0
    scope = f" (section filter: '{args.section}')" if args.section else ""

    print(f"=== Harwick Location Art Audit{scope} ===")
    print(f"Checklist : {args.checklist}")
    print(f"Assets dir: {args.assets_dir}")
    print(f"Progress  : {len(found)} / {total} on disk ({pct:.1f}%) | {len(missing)} missing")
    if args.sync:
        print(f"Sync      : Updated {changes} checkbox(es) in {args.checklist}")
    print()

    if case_mismatches:
        print("!! CASE MISMATCHES (fix filename casing to match <<setBG>> key):")
        for expected, actual in case_mismatches:
            print(f"   expected {expected}.jpg  <-->  found {actual}")
        print()

    if wrong_ext:
        print("!! WRONG FILE EXTENSION (expected .jpg):")
        for expected, actuals in wrong_ext:
            print(f"   expected {expected}.jpg  <-->  found {', '.join(actuals)}")
        print()

    if duplicate_keys:
        print("!! DUPLICATE KEYS IN CHECKLIST:")
        for k, secs in sorted(duplicate_keys.items()):
            print(f"   {k} appears in: {', '.join(secs)}")
        print()

    if checklist_drift and not args.sync:
        print(f"!! CHECKLIST OUT OF SYNC WITH DISK ({len(checklist_drift)} item(s)) -- run with --sync to fix:")
        for k, reason in checklist_drift[:15]:
            print(f"   - {k}: {reason}")
        if len(checklist_drift) > 15:
            print(f"   ... and {len(checklist_drift) - 15} more")
        print()

    if untracked_jpgs:
        print(f"Note: {len(untracked_jpgs)} .jpg file(s) in {args.assets_dir} are not in the checklist:")
        print("  " + ", ".join(untracked_jpgs))
        print()

    if missing:
        print(f"--- Missing Keys ({len(missing)}) ---")
        by_section: Dict[str, List[str]] = {}
        for e in missing:
            by_section.setdefault(e["section"], []).append(e["key"])
        for sec, keys in by_section.items():
            print(f"[{sec}] ({len(keys)}): " + ", ".join(keys))
        print()

        if args.batch > 0:
            next_batch = [e["key"] for e in missing[: args.batch]]
            print(f"--- Next Batch of {len(next_batch)} (paste into a fresh chat) ---")
            print(
                f"Generate the next {len(next_batch)} Harwick location backgrounds in order "
                f"(do NOT repeat any others; verify each exact key against our Location Art Reference):"
            )
            for i, k in enumerate(next_batch, 1):
                print(f"{i}. {k} (assets/locations/{k}.jpg)")
            print()
    else:
        print("All tracked location keys are present on disk!")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
