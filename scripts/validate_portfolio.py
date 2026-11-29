#!/usr/bin/env python3
"""Repeatable publication checks for the portfolio repository.

Checks:
  1. Markdown links and images resolve to files in the repository.
  2. Every case study embeds its diagram and links its diagram source.
  3. SVGs are well-formed, self-contained (no external references) and
     contain no Eraser or other third-party diagram-tool branding.
  4. Tracked text files contain no obvious secrets or sensitive identifiers
     (AWS keys, account IDs, ARNs, IPv4 addresses, private keys, emails).
  5. Optional client denylist: one term per line in the untracked file
     `.confidential-denylist.txt` (never commit that file).
  6. Certification claims: only confirmed certifications appear as achieved.

Exit status is non-zero if any check fails. Standard library only.
"""
from __future__ import annotations

import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []


def tracked_files() -> list[Path]:
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [ROOT / p for p in out.splitlines() if (ROOT / p).is_file()]


def check_links(md_files):
    link = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for target in link.findall(text):
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            path = (md.parent / target.split("#")[0]).resolve()
            if not path.exists():
                errors.append(f"{md.relative_to(ROOT)}: broken link -> {target}")


def check_case_studies():
    for n in range(1, 8):
        matches = list((ROOT / "projects").glob(f"project-{n}-*.md"))
        if len(matches) != 1:
            errors.append(f"expected one case study for project {n}, found {len(matches)}")
            continue
        text = matches[0].read_text(encoding="utf-8")
        for needle in (f"../diagrams/project-{n}-architecture.svg", f"../diagrams/src/project_{n}.py", "## Implementation status"):
            if needle not in text:
                errors.append(f"{matches[0].name}: missing '{needle}'")


def check_svgs():
    svgs = sorted((ROOT / "diagrams").glob("*.svg"))
    if len(svgs) != 7:
        errors.append(f"expected 7 diagrams, found {len(svgs)}")
    for svg in svgs:
        text = svg.read_text(encoding="utf-8")
        try:
            ET.fromstring(text.encode("utf-8"))
        except ET.ParseError as exc:
            errors.append(f"{svg.name}: not well-formed XML ({exc})")
        for ref in re.findall(r'(?:xlink:)?href="([^"]+)"', text):
            if not ref.startswith("#"):
                errors.append(f"{svg.name}: external reference {ref}")
        if re.search(r"eraser|lucid|draw\.io|cloudcraft", text, re.I):
            errors.append(f"{svg.name}: third-party diagram-tool branding found")
        if "<title" not in text or "<desc" not in text:
            errors.append(f"{svg.name}: missing accessible <title>/<desc>")


SENSITIVE = {
    "AWS access key": re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{16}\b"),
    "AWS ARN": re.compile(r"\barn:aws[a-z-]*:"),
    "12-digit account ID": re.compile(r"(?<![\d.#])\d{12}(?![\d.])"),
    "IPv4 address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}"),
    "email address": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
}
# SVG icon path data contains long numbers; only scan human-readable text there.
SVG_TEXT = re.compile(r"<(?:text|title|desc)[^>]*>([^<]*)<")


def check_sensitive(files):
    denylist_file = ROOT / ".confidential-denylist.txt"
    deny = []
    if denylist_file.exists():
        deny = [l.strip() for l in denylist_file.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    for f in files:
        if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip"}:
            errors.append(f"{f.relative_to(ROOT)}: binary/image asset requires manual visual review")
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        if f.suffix.lower() == ".svg":
            text = "\n".join(SVG_TEXT.findall(text))
        for name, rx in SENSITIVE.items():
            for m in rx.finditer(text):
                if name == "IPv4 address" and m.group(0) in {"0.0.0.0", "127.0.0.1"}:
                    continue
                errors.append(f"{f.relative_to(ROOT)}: possible {name}: {m.group(0)[:6]}…")
        for term in deny:
            if re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", text, re.I):
                errors.append(f"{f.relative_to(ROOT)}: denylisted term found (line hidden)")


def check_certifications():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for unconfirmed in ("AI Practitioner", "Cloud Practitioner"):
        if unconfirmed in readme:
            errors.append(f"README.md: unconfirmed certification '{unconfirmed}' listed")
    if "Solutions Architect – Associate" not in readme:
        errors.append("README.md: confirmed certification missing")
    if re.search(r"BSc[^\n]*(completed|graduated)", readme, re.I):
        errors.append("README.md: degree must be shown as in progress")


def main() -> int:
    files = [f for f in tracked_files() if f.name != "validate_portfolio.py"]
    md = [f for f in files if f.suffix == ".md"]
    check_links(md)
    check_case_studies()
    check_svgs()
    check_sensitive(files)
    check_certifications()
    if errors:
        print("FAILED")
        for e in errors:
            print(" -", e)
        return 1
    print(f"PASSED: {len(md)} Markdown files, 7 diagrams, {len(files)} tracked files checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
