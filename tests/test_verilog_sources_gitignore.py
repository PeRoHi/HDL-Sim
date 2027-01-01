"""Issue #17: bundled verilog_sources samples stay tracked; runtime dirs stay ignored."""

from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Keep in sync with .gitignore allowlist and `git ls-files verilog_sources/`.
TRACKED_SAMPLE_DIRS = (
    "alu-test",
    "api_demo",
    "dicetest",
    "movefilter",
    "saikoro",
    "shimohure",
    "shimohure2",
    "silos_code_coverage",
    "silos_code_coverage2",
    "silos_gate",
    "silos_vending",
    "test4add",
    "test-casex_router",
    "testcounter",
    "testDFF",
    "testes",
    "testTFF",
    "toshima",
    "watch",
)


def _check_ignore(relative: str) -> bool:
    result = subprocess.run(
        ["git", "check-ignore", "-q", "--", relative],
        cwd=ROOT,
        check=False,
    )
    return result.returncode == 0


def test_runtime_verilog_sources_dirs_are_ignored() -> None:
    for relative in (
        "verilog_sources/demo/design.v",
        "verilog_sources/rt/rt_dut.v",
        "verilog_sources/untitled/untitled.v",
    ):
        assert _check_ignore(relative), relative


def test_bundled_sample_trees_are_not_ignored() -> None:
    for name in TRACKED_SAMPLE_DIRS:
        sample = ROOT / "verilog_sources" / name
        assert sample.is_dir(), name
        files = sorted(sample.rglob("*.v"))
        assert files, name
        relative = files[0].relative_to(ROOT).as_posix()
        assert not _check_ignore(relative), relative
