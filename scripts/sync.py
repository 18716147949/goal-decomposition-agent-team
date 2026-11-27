#!/usr/bin/env python3
"""Compare this skill against upstream. Read-only by default.

Why this changed: from v2.0.0 the local copy is a fork, not upstream-plus-patches.
The old script cloned upstream, re-applied seven text patches and overwrote SKILL.md,
which would now destroy the rewritten skill. This version fetches upstream into a temp
directory and prints a per-file line delta, so you can see what moved up there before
deciding whether any of it is worth porting by hand.

Usage:  python scripts/sync.py            # fetch upstream, print delta, write nothing
        python scripts/sync.py --show     # also print the upstream SKILL.md headings

Exit:   0 = fetched and compared, 1 = fetch failed
"""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = "https://github.com/18716147949/goal-decomposition-agent-team.git"
SKILL_DIR = Path(__file__).resolve().parents[1]
WATCH = [
    "SKILL.md",
    "skill.yaml",
    "references/gate-checklist.md",
    "references/agent-brief-template.md",
    "references/example.md",
]


def line_count(path: Path) -> int:
    if not path.exists():
        return -1
    return len(path.read_text(encoding="utf-8", errors="replace").splitlines())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--show", action="store_true", help="print upstream SKILL.md headings")
    args = ap.parse_args()

    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "up"
        # Depth 1 is enough: only the watched files are compared.
        proc = subprocess.run(
            ["git", "clone", "--depth", "1", REPO, str(target)],
            capture_output=True, text=True,
        )
        if proc.returncode != 0:
            print("[FAIL] clone failed:", proc.stderr.strip()[:300])
            return 1

        head = subprocess.run(
            ["git", "-C", str(target), "log", "-1", "--format=%h %ad %s", "--date=iso"],
            capture_output=True, text=True,
        ).stdout.strip()
        print(f"upstream HEAD: {head}\n")

        print(f"{'file':38} {'local':>6} {'upstream':>9}  status")
        changed = 0
        for rel in WATCH:
            local_n = line_count(SKILL_DIR / rel)
            up_n = line_count(target / rel)
            if local_n == up_n and local_n > 0:
                status = "same size"
            elif up_n < 0:
                status = "missing upstream"
                changed += 1
            else:
                status = "differs"
                changed += 1
            print(f"{rel:38} {local_n:>6} {up_n:>9}  {status}")

        if args.show:
            print("\n--- upstream SKILL.md headings ---")
            p = target / "SKILL.md"
            if p.exists():
                for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
                    if line.startswith("#"):
                        print(line)

    print(
        "\nThis skill is a fork from v2.0.0. Nothing was written.\n"
        "Port upstream changes by hand into SKILL.md and references/, then re-run verification."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
