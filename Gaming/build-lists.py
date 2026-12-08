#!/usr/bin/env python3
"""Generate and validate the gaming domain lists from per-service sources."""

import argparse
import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SERVICES_DIR = ROOT / "Services"
CATEGORIES_DIR = ROOT / "Categories"
OPTIONAL_DIR = ROOT / "Optional"
HOSTNAME_RE = re.compile(
    r"(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+"
    r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\Z"
)

CATEGORY_MEMBERS = {
    "Launchers": ["Steam", "Epic_Games", "EA", "Battle_net_Activision", "Ubisoft", "GOG", "Amazon_Games"],
    "Storefronts": ["Itch_io", "PC_Stores"],
    "Cloud_Gaming": ["Cloud_Gaming"],
    "Console_Platforms": ["Xbox", "PlayStation", "Nintendo"],
    "Publishers": [
        "EA", "Battle_net_Activision", "Ubisoft", "Bethesda_ZeniMax", "Bungie_Destiny",
        "Take_Two_Rockstar_2K", "Warframe_Digital_Extremes", "Wargaming", "Gaijin",
        "HoYoverse", "Riot_Games", "MMO_and_Other_Games",
    ],
    "Game_Services": [
        "Steam", "Epic_Games", "EA", "Battle_net_Activision", "Riot_Games", "HoYoverse",
        "Bethesda_ZeniMax", "Bungie_Destiny", "Take_Two_Rockstar_2K", "Warframe_Digital_Extremes",
        "Wargaming", "Gaijin", "Battlestate_Tarkov", "Minecraft", "Roblox", "VRChat",
        "Path_of_Exile", "Guild_Wars_2", "Final_Fantasy_XIV", "Forza", "PUBG", "MMO_and_Other_Games",
    ],
    "Anti_Cheat": ["Anti_Cheat_and_Network"],
    "Modding_Community": ["Modding_Community"],
}


def read_list(path: Path) -> list[str]:
    content = path.read_text(encoding="utf-8")
    lines = content.splitlines()
    if content and not content.endswith("\n"):
        raise ValueError(f"Missing final newline: {path.relative_to(ROOT)}")
    for number, line in enumerate(lines, start=1):
        if not line:
            raise ValueError(f"Blank line at {path.relative_to(ROOT)}:{number}")
        if line != line.strip() or line != line.lower():
            raise ValueError(f"Non-normalized hostname at {path.relative_to(ROOT)}:{number}: {line!r}")
        if not HOSTNAME_RE.fullmatch(line):
            raise ValueError(f"Invalid hostname at {path.relative_to(ROOT)}:{number}: {line!r}")
    if len(lines) != len(set(lines)):
        raise ValueError(f"Duplicate entries: {path.relative_to(ROOT)}")
    if lines != sorted(lines):
        raise ValueError(f"List is not sorted: {path.relative_to(ROOT)}")
    return lines


def read_services() -> dict[str, list[str]]:
    files = sorted(SERVICES_DIR.glob("*.lst"))
    if not files:
        raise ValueError("No service lists found in Gaming/Services")
    return {path.stem: read_list(path) for path in files}


def expected_outputs() -> dict[Path, str]:
    services = read_services()
    cdn_domains = read_list(OPTIONAL_DIR / "CDN_Optional.lst")

    missing_services = sorted({name for names in CATEGORY_MEMBERS.values() for name in names} - set(services))
    if missing_services:
        raise ValueError(f"Category references missing service lists: {', '.join(missing_services)}")

    core = set().union(*(set(domains) for domains in services.values()))
    overlap = core.intersection(cdn_domains)
    if overlap:
        raise ValueError(f"Optional CDN entries already exist in core lists: {', '.join(sorted(overlap)[:10])}")

    categories: dict[str, list[str]] = {}
    for category, names in CATEGORY_MEMBERS.items():
        categories[category] = sorted(set().union(*(set(services[name]) for name in names)))

    category_union = set().union(*(set(domains) for domains in categories.values()))
    if category_union != core:
        only_services = sorted(core - category_union)
        only_categories = sorted(category_union - core)
        raise ValueError(
            "Category definitions do not cover the service dataset; "
            f"service-only={only_services[:10]}, category-only={only_categories[:10]}"
        )

    outputs: dict[Path, str] = {}
    for name, domains in categories.items():
        outputs[CATEGORIES_DIR / f"{name}.lst"] = "\n".join(domains) + "\n"

    core_list = sorted(core)
    extended_list = sorted(core.union(cdn_domains))
    outputs[ROOT / "gaming-core.lst"] = "\n".join(core_list) + "\n"
    outputs[ROOT / "gaming-extended-with-cdn.lst"] = "\n".join(extended_list) + "\n"

    outputs[ROOT / "gaming-dnsmasq-nfset.lst"] = "".join(
        f"nftset=/{domain}/4#inet#fw4#vpn_domains\n" for domain in core_list
    )
    outputs[ROOT / "gaming-dnsmasq-ipset.lst"] = "".join(
        f"ipset=/{domain}/vpn_domains\n" for domain in core_list
    )
    outputs[ROOT / "gaming-clashx.lst"] = "".join(
        f"DOMAIN-SUFFIX,{domain}\n" for domain in core_list
    )
    outputs[ROOT / "gaming-kvas.lst"] = "\n".join(core_list) + "\n"
    outputs[ROOT / "gaming-mikrotik-fwd.lst"] = "".join(
        f"/ip dns static add name={domain} type=FWD address-list=allow-domains "
        f"match-subdomain=yes forward-to=localhost\n"
        for domain in core_list
    )
    outputs[ROOT / "gaming-sing-box.json"] = json.dumps(
        {"version": 3, "rules": [{"domain_suffix": core_list}]},
        indent=4,
    ) + "\n"

    index_path = ROOT / "domain-index.csv"
    index_buffer = io.StringIO(newline="")
    writer = csv.writer(index_buffer, lineterminator="\n")
    writer.writerow(["domain", "service_lists", "traffic_class"])
    for domain in sorted(core):
        memberships = sorted(name for name, domains in services.items() if domain in domains)
        writer.writerow([domain, ";".join(memberships), "core"])
    for domain in sorted(cdn_domains):
        writer.writerow([domain, "CDN_Optional", "optional-cdn"])
    outputs[index_path] = index_buffer.getvalue()

    inventory = ["Gaming domain database inventory", ""]
    inventory.extend(f"- `Categories/{name}.lst`: {len(domains)} domains" for name, domains in sorted(categories.items()))
    inventory.extend(f"- `Services/{name}.lst`: {len(domains)} domains" for name, domains in sorted(services.items()))
    inventory.extend([
        f"- `Optional/CDN_Optional.lst`: {len(cdn_domains)} optional CDN hostnames",
        "",
        f"- `gaming-core.lst`: {len(core_list)} unique domains",
        f"- `gaming-extended-with-cdn.lst`: {len(extended_list)} unique domains",
        f"- Generated client formats: {len(core_list)} core domains each",
    ])
    outputs[ROOT / "INVENTORY.txt"] = "\n".join(inventory) + "\n"
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate generated files without writing them")
    args = parser.parse_args()

    try:
        outputs = expected_outputs()
    except (OSError, ValueError, csv.Error) as error:
        print(f"Gaming list validation failed: {error}", file=sys.stderr)
        return 1

    changed = []
    for path, expected in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current == expected:
            continue
        changed.append(path.relative_to(ROOT).as_posix())
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8")

    if changed:
        label = "Out of date" if args.check else "Generated"
        print(f"{label}:")
        for filename in changed:
            print(f" - {filename}")
        return 1 if args.check else 0

    print("Gaming lists are valid and generated files are up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Keep generated category and aggregate files reproducible from Services/.
