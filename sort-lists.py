#!/usr/bin/env python3

import argparse
import sys
from pathlib import Path

DEFAULT_PATTERNS = [
    "Categories/*.lst",
    "Services/*.lst",
    "Gaming/**/*.lst",
]


def sort_group(group: list[str], filename: str) -> list[str]:
    unique: dict[str, str] = {}
    for line in group:
        key = line.casefold()
        duplicate = unique.get(key)
        if duplicate is not None:
            print(f"Duplicate found in {filename}: {line} (duplicate of {duplicate})")
        unique[key] = line
    return sorted(unique.values(), key=str.casefold)


def sort_content(original: str, filename: str = "<input>") -> str:
    lines = original.splitlines()
    groups: list[list[str]] = [[]]
    for line in lines:
        stripped = line.strip()
        if stripped == "":
            if groups[-1]:
                groups.append([])
        else:
            groups[-1].append(stripped)

    if groups and not groups[-1]:
        groups.pop()

    out_lines: list[str] = []
    for i, group in enumerate(groups):
        out_lines.extend(sort_group(group, filename))
        if i != len(groups) - 1:
            out_lines.append("")

    return "\n".join(out_lines) + "\n"


def collect_files(root: Path, patterns: list[str]) -> list[Path]:
    seen = set()
    files = []
    for pattern in patterns:
        for path in sorted(root.glob(pattern)):
            if path.is_file() and path not in seen:
                seen.add(path)
                files.append(path)
    return files


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("patterns", nargs="*", default=DEFAULT_PATTERNS,
                        help="glob patterns relative to --root (default: RAW list locations)")
    parser.add_argument("--root", default=".", help="repository root (default: current directory)")
    parser.add_argument("--check", action="store_true",
                        help="don't write files; exit 1 if any file is not sorted")
    args = parser.parse_args()

    root = Path(args.root)
    changed_files = []

    for path in collect_files(root, args.patterns):
        original = path.read_text(encoding="utf-8")
        new_content = sort_content(original, str(path.relative_to(root)))
        if new_content != original:
            changed_files.append(str(path.relative_to(root)))
            if not args.check:
                path.write_text(new_content, encoding="utf-8")

    if changed_files:
        label = "Not sorted" if args.check else "Sorted"
        print(f"{label}:")
        for filename in changed_files:
            print(f" - {filename}")
        if args.check:
            sys.exit(1)
    else:
        print("All files already sorted.")


if __name__ == "__main__":
    main()
