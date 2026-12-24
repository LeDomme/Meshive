"""Run pip-audit with one time-limited, application-specific exception."""

import datetime as dt
import json
from pathlib import Path
import re
import subprocess
import sys

CVE = "CVE-2026-137940"
# Pillow 13.1.0 is planned for 2027-01-02; allow two days for a follow-up.
EXPIRES = dt.date(2027, 1, 4)
REPOSITORY = Path(__file__).resolve().parents[1]
AFFECTED_API = re.compile(r"\b(?:ImageMath|_imagingmath)\b")


def exception_applies(report: dict, today: dt.date, application: Path) -> bool:
    """Accept only the known, unfixed Pillow finding while the affected API is unused."""
    if today >= EXPIRES:
        return False

    dependencies = report["dependencies"]
    if not dependencies or any("skip_reason" in dep for dep in dependencies):
        return False

    findings = [(dep, vuln) for dep in dependencies for vuln in dep["vulns"]]
    if len(findings) != 1:
        return False

    dependency, vulnerability = findings[0]
    if (
        dependency["name"].lower() != "pillow"
        or dependency["version"] != "13.0.0"
        or CVE not in [vulnerability["id"], *vulnerability.get("aliases", [])]
        or vulnerability["fix_versions"] != []
    ):
        return False

    # Fail closed if application sources are missing or any reference is added.
    # Meshive's image paths decode, resize, convert and encode images; none use
    # ImageMath arithmetic (GHSA-rr9w-vmjp-9cg9).
    sources = list(application.rglob("*.py"))
    return bool(sources) and not any(
        AFFECTED_API.search(source.read_text(encoding="utf-8")) for source in sources
    )


def main() -> int:
    result = subprocess.run(
        ["pip-audit", "backend", "--format", "json", "--aliases", "on", "--desc", "off"],
        cwd=REPOSITORY,
        stdout=subprocess.PIPE,
        text=True,
        check=False,
    )
    print(result.stdout.rstrip())
    if result.returncode == 0:
        return 0
    if result.returncode != 1:
        return result.returncode

    try:
        approved = exception_applies(
            json.loads(result.stdout),
            dt.datetime.now(dt.timezone.utc).date(),
            REPOSITORY / "backend" / "meshive",
        )
    except (KeyError, TypeError, ValueError, OSError):
        # A broken, incomplete or unreadable report must not pass the gate.
        return 1
    if not approved:
        return 1

    print(
        f"::warning::{CVE} in Pillow 13.0.0 is temporarily accepted because "
        f"the affected API is unused. Upgrade when a fix is available; "
        f"exception expires {EXPIRES.isoformat()} UTC."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
