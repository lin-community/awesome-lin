#!/usr/bin/env python3
"""Read-only topological GA release-order planner for lin-community repositories.

Scans local ``lin.toml`` manifests under ``--root``, groups library packages into
0-PKG007 release waves via Kahn's topological sort, highlights index-refresh barrier
packages, and lists ``showcase/`` apps separately.

Pure Python 3 standard library only; zero external dependencies.
"""

from __future__ import annotations

import argparse
from collections import defaultdict, deque
import json
from pathlib import Path
import sys
import tomllib
from typing import Any

SKIP_DIRS = frozenset(
    {
        ".git",
        ".lin",
        ".docs",
        "_lin-plan",
        "_worktrees",
        "lin",
        "awesome-lin",
        "skills",
        "node_modules",
        "target",
        "__pycache__",
    }
)

DEFAULT_BARRIERS = frozenset({"db", "tls", "dynload", "grove", "gzip"})


def _normalize_dep_name(raw_key: str) -> str:
    """Extract canonical lowercase package name from ``owner/name`` or ``name``."""
    return raw_key.split("/")[-1].strip().lower()


def _parse_manifest(path: Path) -> dict[str, Any] | None:
    try:
        with path.open("rb") as fh:
            data = tomllib.load(fh)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        print(f"warning: failed to parse {path}: {exc}", file=sys.stderr)
        return None
    pkg = data.get("package")
    if not isinstance(pkg, dict) or not pkg.get("name"):
        return None
    return data


def _collect_deps(manifest: dict[str, Any]) -> set[str]:
    """Collect normalized package names from dependencies & workspace members."""
    deps: set[str] = set()
    for section in ("dependencies", "dev-dependencies"):
        table = manifest.get(section)
        if not isinstance(table, dict):
            continue
        for key, spec in table.items():
            # Skip local path-only dependencies when computing registry release waves.
            if isinstance(spec, dict) and "path" in spec:
                continue
            deps.add(_normalize_dep_name(key))
    return deps


def _collect_repo_deps(repo_dir: Path, root_manifest: dict[str, Any]) -> set[str]:
    deps = _collect_deps(root_manifest)
    # Include nested workspace sub-package manifests (e.g., grove/src/*/lin.toml)
    # without descending into showcase apps or hidden directories.
    for sub in sorted(repo_dir.rglob("lin.toml")):
        if sub == repo_dir / "lin.toml":
            continue
        rel_parts = sub.relative_to(repo_dir).parts
        if any(p.startswith(".") or p in SKIP_DIRS for p in rel_parts):
            continue
        if "examples" in rel_parts or "tests" in rel_parts or "templates" in rel_parts:
            continue
        sub_manifest = _parse_manifest(sub)
        if sub_manifest is not None:
            deps.update(_collect_deps(sub_manifest))
    return deps


def discover_repos(root: Path) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    """Return ``(libraries, showcases)`` keyed by lowercase package name."""
    libraries: dict[str, dict[str, Any]] = {}
    showcases: dict[str, dict[str, Any]] = {}

    for entry in sorted(root.iterdir()):
        if not entry.is_dir() or entry.name.startswith(".") or entry.name in SKIP_DIRS:
            continue
        if entry.name == "showcase":
            for sc in sorted(entry.iterdir()):
                if not sc.is_dir() or sc.name.startswith("."):
                    continue
                manifest_path = sc / "lin.toml"
                if not manifest_path.is_file():
                    continue
                manifest = _parse_manifest(manifest_path)
                if manifest is None:
                    continue
                pkg = manifest["package"]
                name = str(pkg["name"]).strip().lower()
                showcases[name] = {
                    "name": name,
                    "repo": f"showcase/{sc.name}",
                    "version": str(pkg.get("version", "0.0.0")),
                    "deps": sorted(_collect_repo_deps(sc, manifest)),
                }
            continue

        manifest_path = entry / "lin.toml"
        if not manifest_path.is_file():
            continue
        manifest = _parse_manifest(manifest_path)
        if manifest is None:
            continue
        pkg = manifest["package"]
        name = str(pkg["name"]).strip().lower()
        libraries[name] = {
            "name": name,
            "repo": entry.name,
            "version": str(pkg.get("version", "0.0.0")),
            "deps": sorted(_collect_repo_deps(entry, manifest)),
        }

    return libraries, showcases


def compute_waves(
    libraries: dict[str, dict[str, Any]],
) -> tuple[list[list[str]], list[str], dict[str, set[str]], dict[str, set[str]]]:
    """Run Kahn's algorithm grouped into parallelizable release waves."""
    names = set(libraries)
    local_deps: dict[str, set[str]] = {}
    dependents: dict[str, set[str]] = defaultdict(set)
    indegree: dict[str, int] = {}

    for name, info in libraries.items():
        # Filter to local library repos and drop self-references (e.g., workspace sub-crates).
        dset = {d for d in info["deps"] if d in names and d != name}
        local_deps[name] = dset
        indegree[name] = len(dset)
        for dep in dset:
            dependents[dep].add(name)

    waves: list[list[str]] = []
    ready = deque(sorted(n for n, deg in indegree.items() if deg == 0))
    visited: set[str] = set()

    while ready:
        wave = sorted(ready)
        ready.clear()
        waves.append(wave)
        next_ready: list[str] = []
        for node in wave:
            visited.add(node)
            for nxt in dependents.get(node, ()):
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    next_ready.append(nxt)
        ready.extend(sorted(next_ready))

    cycles = sorted(names - visited)
    return waves, cycles, local_deps, dependents


def build_plan(
    root: Path,
    barriers: frozenset[str],
) -> dict[str, Any]:
    libraries, showcases = discover_repos(root)
    waves, cycles, local_deps, dependents = compute_waves(libraries)

    wave_records: list[dict[str, Any]] = []
    for idx, wave_names in enumerate(waves):
        items: list[dict[str, Any]] = []
        wave_barriers: list[str] = []
        for name in wave_names:
            info = libraries[name]
            down = sorted(dependents.get(name, set()))
            is_barrier = name in barriers
            if is_barrier:
                wave_barriers.append(name)
            items.append(
                {
                    "name": name,
                    "repo": info["repo"],
                    "version": info["version"],
                    "local_deps": sorted(local_deps[name]),
                    "dependents_count": len(down),
                    "barrier": is_barrier,
                }
            )
        wave_records.append(
            {
                "wave": idx,
                "packages": items,
                "barriers": wave_barriers,
            }
        )

    showcase_records: list[dict[str, Any]] = []
    lib_names = set(libraries)
    for name in sorted(showcases):
        info = showcases[name]
        showcase_records.append(
            {
                "name": name,
                "repo": info["repo"],
                "version": info["version"],
                "local_deps": sorted(d for d in info["deps"] if d in lib_names),
            }
        )

    return {
        "root": root.name,
        "total_libraries": len(libraries),
        "total_showcases": len(showcases),
        "wave_count": len(wave_records),
        "cycles": cycles,
        "waves": wave_records,
        "showcases": showcase_records,
    }


def print_text_plan(plan: dict[str, Any]) -> None:
    print(
        f"GA Release Plan: {plan['total_libraries']} libraries in "
        f"{plan['wave_count']} waves, {plan['total_showcases']} showcases"
    )
    if plan["cycles"]:
        print(f"ERROR: dependency cycle detected among: {', '.join(plan['cycles'])}")
    for wave in plan["waves"]:
        idx = wave["wave"]
        pkgs = wave["packages"]
        barriers = wave["barriers"]
        suffix = (
            f"  [BARRIER -> wait index refresh: {', '.join(barriers)}]"
            if barriers
            else ""
        )
        print(f"\nWave {idx} ({len(pkgs)} packages){suffix}:")
        for p in pkgs:
            mark = " [BARRIER]" if p["barrier"] else ""
            deps_str = f" <- {', '.join(p['local_deps'])}" if p["local_deps"] else ""
            label = f"{p['repo']} ({p['name']})" if p["repo"] != p["name"] else p["name"]
            print(
                f"  - {label}@{p['version']} (dependents={p['dependents_count']}){mark}{deps_str}"
            )
    if plan["showcases"]:
        print(f"\nShowcases ({len(plan['showcases'])} apps, after final library wave):")
        for sc in plan["showcases"]:
            deps_str = f" <- {', '.join(sc['local_deps'])}" if sc["local_deps"] else ""
            print(f"  - {sc['repo']}@{sc['version']}{deps_str}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute 0-PKG007 topological GA release waves for local Lin packages."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[2],
        help="Workspace root directory containing lin-community repos.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit the release plan as JSON.",
    )
    parser.add_argument(
        "--check-cycles",
        action="store_true",
        help="Exit non-zero if any dependency cycle is detected.",
    )
    parser.add_argument(
        "--barrier",
        action="append",
        default=None,
        help="Override barrier package name (repeatable; defaults to db,tls,dynload,grove,gzip).",
    )
    args = parser.parse_args()

    barriers = (
        frozenset(b.strip().lower() for b in args.barrier if b.strip())
        if args.barrier
        else DEFAULT_BARRIERS
    )
    plan = build_plan(args.root.resolve(), barriers)

    if args.json:
        print(json.dumps(plan, indent=2, ensure_ascii=False))
    else:
        print_text_plan(plan)

    if args.check_cycles and plan["cycles"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
