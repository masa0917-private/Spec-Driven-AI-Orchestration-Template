from __future__ import annotations

import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Iterator


@dataclass(frozen=True)
class Match:
    path: Path
    line_no: int
    line: str


def repo_root() -> Path:
    # scripts/replay_docs_20251218.py -> repo root
    return Path(__file__).resolve().parents[1]


def run(cmd: list[str], cwd: Path) -> tuple[int, str, str]:
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd),
            text=True,
            capture_output=True,
            check=False,
        )
        return proc.returncode, proc.stdout, proc.stderr
    except FileNotFoundError as e:
        return 127, "", str(e)


def iter_text_files(root: Path, globs: Iterable[str]) -> Iterator[Path]:
    for pattern in globs:
        yield from root.rglob(pattern)


def find_matches(paths: Iterable[Path], needle: str) -> list[Match]:
    needle_lower = needle.casefold()
    results: list[Match] = []

    for path in paths:
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue

        for i, line in enumerate(text.splitlines(), start=1):
            if needle_lower in line.casefold():
                results.append(Match(path=path, line_no=i, line=line.rstrip("\n")))

    return results


def print_header(title: str) -> None:
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)


def summarize_git_state(root: Path) -> None:
    print_header("Git status")
    code, out, err = run(["git", "status", "-sb"], cwd=root)
    if code == 0:
        print(out.rstrip())
    else:
        print("git status failed (non-fatal)")
        if err.strip():
            print(err.rstrip())

    print_header("Working tree changes (porcelain)")
    code, out, err = run(["git", "status", "--porcelain=v1"], cwd=root)
    if code == 0:
        if out.strip():
            print(out.rstrip())
        else:
            print("(clean)")
    else:
        print("git status --porcelain failed (non-fatal)")
        if err.strip():
            print(err.rstrip())


def main() -> int:
    root = repo_root()
    os.chdir(root)

    print_header(f"Replay checks for 2025-12-18 docs work\nRepo: {root}")

    summarize_git_state(root)

    print_header("Key assertions presence checks")
    search_roots = [root / "docs", root]
    search_globs = ["*.md", "*.mdc", "*.txt"]
    paths: list[Path] = []
    for base in search_roots:
        if base.exists():
            paths.extend(iter_text_files(base, search_globs))

    required_markers = [
        # Cline external rules (Cursor/Windsurf)
        ".cursorrules",
        ".cursor/rules/",
        ".windsurfrules",
        "external-rules.ts",
        "rules.mdx",
        # Cline MCP settings
        "cline_mcp_settings.json",
        "globalStorage",
        "Secret Storage",
        "McpHub.ts",
        "McpOAuthManager.ts",
        # Specific URLs noted in the alignment context
        "https://github.com/cline/cline/blob/main/docs/mcp/configuring-mcp-servers.mdx",
        "https://github.com/cline/cline/blob/main/docs/mcp/mcp-marketplace.mdx",
        "https://github.com/cline/cline/blob/main/src/services/mcp/McpHub.ts",
        "https://github.com/cline/cline/blob/main/src/services/mcp/McpOAuthManager.ts",
    ]

    missing: list[str] = []

    for marker in required_markers:
        matches = find_matches(paths, marker)
        if not matches:
            missing.append(marker)
            print(f"[MISSING] {marker}")
            continue

        print(f"[OK] {marker} ({len(matches)} hit(s))")
        for m in matches[:3]:
            rel = m.path.relative_to(root)
            print(f"  - {rel}:{m.line_no}: {m.line.strip()}")

    if missing:
        print_header("Result")
        print("FAIL: some required markers were not found.")
        for marker in missing:
            print(f"- {marker}")
        return 1

    print_header("Result")
    print("PASS: all required markers found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
