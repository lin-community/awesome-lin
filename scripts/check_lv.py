#!/usr/bin/env python3
"""Read-only ecosystem layering & hygiene checker for awesome-lin (Spec 81 §5.2).

Zero third-party dependencies. Checks 7 rules:
  1. Diagram-to-listing completeness (README.zh-CN.md entries present in L0-L4 block)
  2. Zero cross-layer double-listing ambiguity in L0-L4 diagram
  3. EN/ZH GitHub link set parity
  4. Local lin.toml DAG: zero cycles, zero upward edges, zero library path deps,
     retired package active edges, AND intra-layer 3 iron rules (no intra-layer
     mutual/cycle edges, explicit high->low direction allowlist)
  5. FFI / Pure boundary consistency (with exemptions: web, bindgen, lin-audit)
  6. L4 dynload coverage & minimum lin >=0.21.0 for active lin-community/* libs
  7. 13 self-maintained showcase baseline (registered, CI workflow, lin.lock)

Usage:
  PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_lv.py [--root <workspace>] [--stage all|L0|L1|L2|L3|L4|grove|showcase] [--min-lin 0.21.0] [--strict] [--json]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Set, Tuple

RETIRED_PKGS = {
    "crypto",
    "hmac",
    "png",
    "prop-test",
    "qr",
    "sprout",
    "web-api",
    "webui",
}

FFI_EXEMPTIONS = {
    "web": "JS/WASM host interop (@Extern(\"__lin_web_*\"))",
    "bindgen": "code generator templates containing FFI syntax strings",
    "lin-audit": "audit rule definitions matching FFI keywords",
}

DYNLOAD_EXEMPTIONS = {
    "dynload",
    "godot",
    "lin-tls",
    "lin-grpc",
}

SELF_SHOWCASES = [
    "api-gateway-example",
    "edge-aiot-replay",
    "grove-pulse",
    "ops-tui",
    "local-ai-desk",
    "ruoyi-lin",
    "secure-core-multiplatform",
    "iron-bastion",
    "jump-quest",
    "media-pdf-studio",
    "neon-survivor-2d",
    "stage3d-sandbox",
    "voxel-craft",
]

# Explicit allowlist of legitimate intra-layer unidirectional edges (high -> low abstraction).
# Any other intra-layer edge is flagged under the 3 iron rules for manual review.
ALLOWED_INTRA_LAYER_EDGES: Set[Tuple[str, str]] = {
    # L1: higher-level pure primitives -> lower-level pure primitives
    ("supervisor", "resilience"),
    ("pqc", "asn1"),
    ("url", "encoding"),
    ("url", "bytes"),
    ("glob", "regex"),
    ("tar", "gzip"),
    ("zip", "gzip"),
    ("zip", "bytes"),
    ("toml", "datetime"),
    ("yaml", "bytes"),
    ("protobuf", "bytes"),
    ("msgpack", "bytes"),
    ("lz4", "bytes"),
    ("brotli", "bytes"),
    ("zstd-pure", "bytes"),
    ("xml", "bytes"),
    ("csv", "bytes"),
    ("router", "url"),
    ("json-schema", "regex"),
    ("cron", "tzdb"),
    ("decimal", "bytes"),
    ("hpke", "pqc"),
    ("hpke", "blake3"),
    ("ip-trie", "bytes"),
    ("bridge-core", "bytes"),
    ("gzip", "bytes"),
    ("tar", "bytes"),
    ("protobuf", "gen-kit"),
    ("gen-kit", "bytes"),
    ("rsa", "asn1"),
    ("sanitize", "url"),
    ("sanitize", "bytes"),
    ("validator", "regex"),
    ("validator", "url"),
    ("validator", "decimal"),
    # L2: higher-level engines -> lower-level engines/facades
    ("loom", "web"),
    ("orm", "db"),
    ("orm", "sql-builder"),
    ("db", "sql-builder"),
    ("media", "audio"),
    ("media", "image"),
    ("media", "mp3"),
    ("mp3", "audio"),
    ("audio-mixer", "audio"),
    ("gui", "draw2d"),
    ("gui", "font"),
    ("gui", "text"),
    ("gui", "image"),
    ("gui-kit", "gui"),
    ("draw2d", "image"),
    ("draw2d", "font"),
    ("text", "font"),
    ("icons", "draw2d"),
    ("svg", "draw2d"),
    ("svg", "image"),
    ("diagram", "svg"),
    ("diagram", "draw2d"),
    ("diagram", "icons"),
    ("render3d", "gltf"),
    ("render3d", "image"),
    ("render3d", "draw2d"),
    ("physics3d", "render3d"),
    ("grpc", "tls"),
    ("grpc", "smart-socket"),
    ("ws", "tls"),
    ("ws", "smart-socket"),
    ("tlcp", "tls"),
    ("smux", "smart-socket"),
    ("smux", "tls"),
    ("quic", "tls"),
    ("smart-http", "smart-socket"),
    ("smart-http", "tls"),
    ("smart-http", "tlcp"),
    ("fs-bare", "storage"),
    ("vmm", "fs-bare"),
    ("vmm", "net-bare"),
    # L3: higher-level domain apps/protocols -> lower-level domain protocols
    ("acme", "jwt"),
    ("acme", "dns"),
    ("acme", "grove"),
    ("aws", "grove"),
    ("cdp", "grove"),
    ("clickhouse", "grove"),
    ("k8s", "grove"),
    ("keyring", "grove"),
    ("nacos", "grove"),
    ("search", "grove"),
    ("ssg", "grove"),
    ("web-kit", "grove"),
    ("grove", "jwt"),
    ("grove", "prometheus"),
    ("grove", "otel"),
    ("grove", "markdown"),
    ("grove", "highlight"),
    ("grove", "chart"),
    ("authz", "expr"),
    ("config", "dotenv"),
    ("config", "fsnotify"),
    ("docx", "chart"),
    ("flags", "expr"),
    ("flags", "config"),
    ("gb28181", "rtsp"),
    ("nmea", "can"),
    ("pptx", "chart"),
    ("queue", "redis"),
    ("repl", "expr"),
    ("repl", "ansi"),
    ("console", "ansi"),
    ("console", "prompt"),
    ("report", "xlsx"),
    ("report", "pdf-gen"),
    ("report", "chart"),
    ("report", "barcode"),
    ("service", "config"),
    ("service", "nacos"),
    ("service", "etcd"),
    ("service", "otel"),
    ("service", "prometheus"),
    ("uds", "can"),
    ("s3", "aws"),
    ("oauth2", "jwt"),
    ("auth-extra", "oauth2"),
    ("auth-extra", "jwt"),
    ("socket-io", "engine-io"),
    ("agent", "llm"),
    ("agent", "mcp"),
    ("mcp", "openapi"),
    ("ssg", "markdown"),
    ("ssg", "highlight"),
    ("tui", "prompt"),
    ("tui", "chart"),
    ("tui", "markdown"),
    ("web-kit", "htmx"),
    ("nacos", "grpc"),
    ("k8s", "openapi"),
    ("web-kit", "openapi"),
    ("agent", "tiktoken"),
    ("agent", "expr"),
    ("replay", "input"),
    ("smart-mqtt", "mqtt"),
    ("ruoyi-lin", "web-kit"),
    # L4: native wrappers -> dynload / lower-level FFI
    ("dialogs", "dynload"),
    ("ffmpeg", "dynload"),
    ("gfx-ffi", "dynload"),
    ("glfw", "dynload"),
    ("grove-webview", "dynload"),
    ("jpeg", "dynload"),
    ("llama", "dynload"),
    ("miniaudio", "dynload"),
    ("onnxruntime", "dynload"),
    ("openal", "dynload"),
    ("raylib", "dynload"),
    ("sdl3", "dynload"),
    ("sqlite", "dynload"),
    ("webp", "dynload"),
    ("wgpu", "dynload"),
    ("window", "dynload"),
    ("zstd", "dynload"),
    ("window", "glfw"),
    ("grove-webview", "window"),
    ("grove-webview", "dialogs"),
    ("gfx-ffi", "wgpu"),
    ("gfx-ffi", "window"),
    ("ble", "dynload"),
    ("duckdb", "dynload"),
    ("hvf", "dynload"),
    ("kvm", "dynload"),
    ("pcsc", "dynload"),
    ("serial", "dynload"),
    ("video-hw", "dynload"),
    ("arbor", "lindb"),
    ("arbor", "sqlite"),
    ("arbor", "dts"),
    ("arbor", "llama"),
    ("arbor", "onnxruntime"),
}

# Sections in README.zh-CN.md that hold catalog package/tool entries (not Showcase/Official).
SKIP_LISTING_SECTIONS = {
    "生态目标与验收标准",
    "生态就绪度（Are We Ready Yet?）",
    "生态分层",
    "目录",
    "官方与核心",
    "实战案例",
    "如何参与贡献",
    "开源协议",
}


def parse_layer_diagram(readme_text: str) -> Tuple[Dict[str, List[str]], List[Tuple[str, str, str]]]:
    """Parse L0-L4 text diagram block into {pkg: [layers]} and duplicate notes."""
    m = re.search(r"## (?:生态分层|Ecosystem Layering).*?```text\n(.*?)```", readme_text, re.S)
    if not m:
        return {}, []
    block = m.group(1)
    pkg_layers: Dict[str, List[str]] = defaultdict(list)
    cur_layer = ""
    for raw_line in block.splitlines():
        line = raw_line.strip()
        if not line or line.startswith(("──", "--", "══", "==")):
            continue
        lm = re.match(r"^(L[0-4])\b", line)
        if lm:
            cur_layer = lm.group(1)
            continue
        if cur_layer not in ("L1", "L2", "L3", "L4"):
            continue
        if ":" not in line and "：" not in line:
            continue
        rhs = re.split(r"[:：]", line, maxsplit=1)[1]
        # Strip parenthetical annotations so Trait examples don't count as double listings.
        cleaned = re.sub(r"\([^)]*\)", "", rhs)
        # Split on commas, semicolons, and arrows `->`
        for tok in re.split(r"[,;]|->", cleaned):
            name = tok.strip()
            if not name or " " in name:
                continue
            if name == ".github":
                continue
            if cur_layer not in pkg_layers[name]:
                pkg_layers[name].append(cur_layer)
    dupes = []
    for pkg, layers in sorted(pkg_layers.items()):
        if len(layers) > 1:
            dupes.append((pkg, ",".join(layers), f"package '{pkg}' appears in multiple layers: {layers}"))
    return dict(pkg_layers), dupes


def parse_zh_listings(readme_zh: str) -> Tuple[Set[str], Set[str], Set[str]]:
    """Return (all_catalog_pkgs, ffi_tagged_pkgs, registered_showcases)."""
    catalog: Set[str] = set()
    ffi_tagged: Set[str] = set()
    showcases: Set[str] = set()
    cur_section = ""
    link_pat = re.compile(r"^- \[([^\]]+)\]\(https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)(?:/[^)]*)?\)")
    for line in readme_zh.splitlines():
        hm = re.match(r"^## (.+)$", line.strip())
        if hm:
            cur_section = hm.group(1).strip()
            continue
        lm = link_pat.match(line.strip())
        if not lm:
            continue
        owner, repo = lm.group(2), lm.group(3)
        if cur_section == "实战案例":
            showcases.add(repo)
            continue
        if cur_section in SKIP_LISTING_SECTIONS:
            continue
        if repo == ".github":
            continue
        # Only track lin-community/* and external FFI/tool packages in catalog listings.
        if owner in ("lin-community", "linlang-dev") or "(ffi)" in line or repo in ("lin-tls", "lin-grpc", "dts"):
            # Skip non-package meta repos like awesome-lin if needed? Actually diagram lists awesome-lin/skills!
            catalog.add(repo)
            tm = re.search(r"`\(([^)]+)\)`", line)
            if tm and re.search(r"\bffi\b", tm.group(1)):
                ffi_tagged.add(repo)
    return catalog, ffi_tagged, showcases


def extract_github_links(text: str) -> Set[str]:
    pat = re.compile(r"https://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)")
    return set(pat.findall(text))


def parse_semver(spec: str) -> Tuple[int, int, int, int, Tuple[Tuple[int, object], ...]] | None:
    """Parse SemVer including prerelease tags so 0.22.0-rc.1 < 0.22.0-rc.2 < 0.22.0."""
    m = re.search(r"(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?", spec)
    if not m:
        return None
    major, minor, patch = int(m.group(1)), int(m.group(2)), int(m.group(3))
    pre_raw = m.group(4)
    if not pre_raw:
        return (major, minor, patch, 1, ())
    pre_parts: List[Tuple[int, object]] = []
    for tok in pre_raw.split("."):
        if tok.isdigit():
            pre_parts.append((0, int(tok)))
        else:
            pre_parts.append((1, tok))
    return (major, minor, patch, 0, tuple(pre_parts))


def parse_version_tuple(spec: str) -> Tuple[int, int, int] | None:
    sv = parse_semver(spec)
    if sv is None:
        return None
    return sv[0], sv[1], sv[2]


def parse_lin_toml(path: Path) -> Dict[str, object]:
    """Minimal TOML reader for lin.toml [package] and [dependencies]."""
    text = path.read_text(encoding="utf-8")
    section = ""
    pkg_name = ""
    lin_req = ""
    deps: List[Tuple[str, str, bool]] = []  # (dep_repo, raw_val, is_path)
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        sm = re.match(r"^\[([^\]]+)\]$", line)
        if sm:
            section = sm.group(1).strip()
            continue
        if "=" not in line:
            continue
        key, val = [x.strip() for x in line.split("=", 1)]
        key_clean = key.strip('"').strip("'")
        if section == "package":
            if key_clean == "name":
                pkg_name = val.strip('"').strip("'")
            elif key_clean == "lin":
                lin_req = val.strip('"').strip("'")
        elif section == "dependencies":
            is_path = "path" in val and ("path =" in val or "path=" in val)
            dep_repo = ""
            if "/" in key_clean:
                dep_repo = key_clean.split("/", 1)[1]
            else:
                pm = re.search(r'pkg\s*=\s*"([^"]+)"', val)
                if pm and "/" in pm.group(1):
                    dep_repo = pm.group(1).split("/", 1)[1]
                else:
                    dep_repo = key_clean
            deps.append((dep_repo, val, is_path))
    return {"name": pkg_name, "lin": lin_req, "deps": deps}


def scan_repo_ffi(repo_dir: Path) -> bool:
    """Return True if any non-test .lin file imports std.ffi/core.ffi or uses @Extern/@Link."""
    pat = re.compile(r"\bimport\s+(?:std|core)\.ffi\b|@Extern\b|@Link\b")
    for root, dirs, files in os.walk(repo_dir):
        dirs[:] = [d for d in dirs if d not in (".git", ".lin", "cache", "out", "target", "node_modules")]
        for fn in files:
            if not fn.endswith(".lin") or fn.endswith("_test.lin"):
                continue
            p = Path(root) / fn
            try:
                txt = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            if pat.search(txt):
                return True
    return False


def layer_num(layer: str) -> int:
    return {"L0": 0, "L1": 1, "L2": 2, "L3": 3, "L4": 4}.get(layer, -1)


def find_cycles(graph: Dict[str, List[str]]) -> List[List[str]]:
    visited: Dict[str, int] = {}  # 0=unvisited, 1=stack, 2=done
    stack: List[str] = []
    cycles: List[List[str]] = []
    seen_sigs: Set[Tuple[str, ...]] = set()

    def dfs(u: str) -> None:
        visited[u] = 1
        stack.append(u)
        for v in graph.get(u, []):
            st = visited.get(v, 0)
            if st == 1:
                idx = stack.index(v)
                cyc = stack[idx:] + [v]
                sig = tuple(sorted(stack[idx:]))
                if sig not in seen_sigs:
                    seen_sigs.add(sig)
                    cycles.append(cyc)
            elif st == 0 and v in graph:
                dfs(v)
        stack.pop()
        visited[u] = 2

    for node in sorted(graph.keys()):
        if visited.get(node, 0) == 0:
            dfs(node)
    return cycles


def repo_stage(repo: str, pkg_layers: Dict[str, List[str]]) -> str:
    if repo == "grove":
        return "grove"
    if repo in RETIRED_PKGS:
        return "retired"
    layers = pkg_layers.get(repo, [])
    if len(layers) == 1 and layers[0] in ("L1", "L2", "L3", "L4"):
        return layers[0]
    return "other"


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only LV layering checker for awesome-lin.")
    parser.add_argument("--root", default="..", help="Workspace root containing awesome-lin and community repos")
    parser.add_argument(
        "--stage",
        default="all",
        choices=["all", "L0", "L1", "L2", "L3", "L4", "grove", "showcase"],
        help="Limit checks to a specific Stage/Gate (default: all)",
    )
    parser.add_argument(
        "--min-lin",
        default="0.21.0",
        help="Minimum required [package].lin version for active repos (default: 0.21.0; use 0.22.0 for 0.22.0 closing)",
    )
    parser.add_argument("--strict", action="store_true", help="Treat warnings (e.g. L4 dynload, showcase lock, lin version lag) as errors")
    parser.add_argument("--json", action="store_true", help="Emit JSON report")
    args = parser.parse_args()

    min_lin_tuple = parse_semver(args.min_lin)
    if min_lin_tuple is None:
        print(f"invalid --min-lin version: {args.min_lin}", file=sys.stderr)
        return 2

    stage = args.stage
    check_l0 = stage in ("all", "L0")
    check_repos = stage in ("all", "L1", "L2", "L3", "L4", "grove")
    check_showcase = stage in ("all", "showcase")

    awesome_dir = Path(__file__).resolve().parent.parent
    ws = Path(args.root).resolve()
    readme_zh_path = awesome_dir / "README.zh-CN.md"
    readme_en_path = awesome_dir / "README.md"

    readme_zh = readme_zh_path.read_text(encoding="utf-8")
    readme_en = readme_en_path.read_text(encoding="utf-8")

    errors: Dict[str, List[str]] = defaultdict(list)
    warnings: Dict[str, List[str]] = defaultdict(list)

    # Rules 1 & 2: diagram completeness & zero cross-layer duplicates
    pkg_layers, dupes = parse_layer_diagram(readme_zh)
    catalog, ffi_tagged, reg_showcases = parse_zh_listings(readme_zh)
    en_links = extract_github_links(readme_en)
    zh_links = extract_github_links(readme_zh)

    if check_l0:
        for pkg in sorted(catalog):
            if pkg not in pkg_layers:
                errors["missing_in_diagram"].append(pkg)
        for pkg, layers, msg in dupes:
            errors["double_listed_in_diagram"].append(f"{pkg} ({layers})")

        # Rule 3: EN/ZH link parity
        for l in sorted(en_links - zh_links):
            errors["link_parity"].append(f"EN-only: {l}")
        for l in sorted(zh_links - en_links):
            errors["link_parity"].append(f"ZH-only: {l}")

    # Build local lin.toml graph (exclude awesome-lin, lin, _worktrees, showcase)
    graph: Dict[str, List[str]] = {}
    meta: Dict[str, Dict[str, object]] = {}
    skip_dirs = {"lin", "_worktrees", "_lin-plan", "awesome-lin", "showcase", ".docs", ".lin"}
    if ws.is_dir():
        for entry in sorted(ws.iterdir()):
            if not entry.is_dir() or entry.name.startswith(".") or entry.name in skip_dirs:
                continue
            toml_path = entry / "lin.toml"
            if not toml_path.is_file():
                continue
            parsed = parse_lin_toml(toml_path)
            repo = entry.name
            meta[repo] = parsed
            graph[repo] = [dep_repo for dep_repo, _, _ in parsed["deps"]]  # type: ignore[index]

    selected_repos: Set[str] = set()
    if check_repos:
        if stage == "all":
            selected_repos = set(meta.keys())
        else:
            selected_repos = {r for r in meta.keys() if repo_stage(r, pkg_layers) == stage}

        for repo in sorted(selected_repos):
            for dep_repo, raw_val, is_path in meta[repo]["deps"]:  # type: ignore[index]
                if is_path:
                    errors["lib_path_deps"].append(f"{repo} -> {dep_repo} ({raw_val})")
                if dep_repo in RETIRED_PKGS:
                    errors["retired_pkg_deps"].append(f"{repo} -> {dep_repo}")

        # Rule 4: Cycles, upward cross-layer edges & intra-layer 3 iron rules
        for cyc in find_cycles(graph):
            if stage == "all" or any(n in selected_repos for n in cyc):
                errors["cycles"].append(" -> ".join(cyc))

        for repo in sorted(selected_repos):
            deps = graph.get(repo, [])
            rl = pkg_layers.get(repo, [])
            if len(rl) != 1:
                continue
            rn = layer_num(rl[0])
            for dep in deps:
                dl = pkg_layers.get(dep, [])
                if len(dl) != 1:
                    continue
                dn = layer_num(dl[0])
                if rn < dn and rn in (1, 2, 3):
                    errors["upward_layer_edges"].append(f"{repo}({rl[0]}) -> {dep}({dl[0]})")
                elif rn == dn and rn in (1, 2, 3, 4):
                    if repo in graph.get(dep, []):
                        errors["intra_layer_mutual"].append(f"{repo}({rl[0]}) <-> {dep}({dl[0]})")
                    elif (repo, dep) not in ALLOWED_INTRA_LAYER_EDGES:
                        warnings["intra_layer_unregistered"].append(f"{repo}({rl[0]}) -> {dep}({dl[0]})")

        # Rule 5: FFI / Pure boundary consistency
        for repo in sorted(selected_repos):
            repo_dir = ws / repo
            if repo in FFI_EXEMPTIONS:
                continue
            has_ffi = scan_repo_ffi(repo_dir)
            if has_ffi and repo in catalog and repo not in ffi_tagged:
                errors["ffi_missing_tag"].append(repo)

        # Rule 6: L4 dynload coverage & minimum lin version
        for repo in sorted(selected_repos):
            if repo in RETIRED_PKGS:
                continue
            layers = pkg_layers.get(repo, [])
            if "L4" in layers and repo in ffi_tagged and repo not in DYNLOAD_EXEMPTIONS:
                if "dynload" not in graph.get(repo, []):
                    warnings["l4_missing_dynload"].append(repo)
            lin_req = str(meta[repo].get("lin", ""))
            vt = parse_semver(lin_req)
            if vt is None or vt < min_lin_tuple:
                warnings["lin_version_lag"].append(f"{repo} (lin={lin_req or '<missing>'})")

    # Rule 7: 13 self-maintained showcase baseline
    if check_showcase:
        sc_root = ws / "showcase"
        for sc in SELF_SHOWCASES:
            if sc not in reg_showcases:
                warnings["showcase_unregistered"].append(sc)
            sc_dir = sc_root / sc
            if not sc_dir.is_dir():
                continue
            if not (sc_dir / ".github" / "workflows").is_dir():
                warnings["showcase_missing_ci"].append(sc)
            for toml in sorted(sc_dir.rglob("lin.toml")):
                if any(part in (".git", ".lin", "cache", "out", "node_modules") for part in toml.parts):
                    continue
                if not (toml.parent / "lin.lock").is_file():
                    rel = toml.parent.relative_to(sc_root)
                    warnings["showcase_missing_lock"].append(str(rel))

    report = {
        "stats": {
            "stage": stage,
            "min_lin": args.min_lin,
            "diagram_pkgs": len(pkg_layers),
            "catalog_pkgs": len(catalog),
            "local_repos": len(meta),
            "selected_repos": len(selected_repos),
            "en_links": len(en_links),
            "zh_links": len(zh_links),
            "error_count": sum(len(v) for v in errors.values()),
            "warning_count": sum(len(v) for v in warnings.values()),
        },
        "errors": dict(sorted(errors.items())),
        "warnings": dict(sorted(warnings.items())),
    }

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        st = report["stats"]
        print(
            f"check_lv: stage={st['stage']} min_lin={st['min_lin']} diagram={st['diagram_pkgs']} "
            f"catalog={st['catalog_pkgs']} local_repos={st['local_repos']} selected={st['selected_repos']} "
            f"errors={st['error_count']} warnings={st['warning_count']}"
        )
        for k, vals in sorted(errors.items()):
            print(f"ERROR [{k}] ({len(vals)}): " + ", ".join(vals))
        for k, vals in sorted(warnings.items()):
            print(f"WARN  [{k}] ({len(vals)}): " + ", ".join(vals))

    has_err = report["stats"]["error_count"] > 0
    has_warn = report["stats"]["warning_count"] > 0
    if has_err or (args.strict and has_warn):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
