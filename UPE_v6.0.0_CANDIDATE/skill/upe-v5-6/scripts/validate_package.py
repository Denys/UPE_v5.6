#!/usr/bin/env python3
"""Validate the UPE 6 candidate directory or an extracted skill."""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

import yaml

VERSION = "6.0.0"
SKILL_NAME = "upe-v5-6"
FULL_REFERENCE = f"references/UPE_v{VERSION}_FULL_REFERENCE.md"
KERNEL_LIMITS = {
    f"references/UPE_v{VERSION}_PROJECT_INSTRUCTIONS_KERNEL.md": 8000,
    f"references/UPE_v{VERSION}_PORTABLE_KERNEL.md": 6000,
}
VERSION_FIELDS = {
    "assets/capability_registry_template.yaml": ("framework_version",),
    "assets/upe_state_template.yaml": ("upe_state", "version"),
    "evals/acceptance_cases.yaml": ("framework_version",),
    "evals/terminal_audit_cases.yaml": ("framework_version",),
    "evals/web_work_native_subagent_cases.yaml": ("framework_version",),
    "evals/assurance_mode_cases.yaml": ("framework_version",),
}
CSV_HEADERS = {
    "evals/trigger_cases.csv": ["class", "prompt", "expected"],
    "evals/terminal_audit_trigger_cases.csv": ["id", "input", "expected", "reason"],
}
REQUIRED = (
    "SKILL.md",
    "agents/openai.yaml",
    "assets/icon.svg",
    "assets/evaluation_report_template.md",
    FULL_REFERENCE,
    "references/CAPABILITY_PLUGIN_OPPORTUNITY_SCAN.md",
    "references/CODEX_RUNTIME_PROFILE.md",
    "references/EXECUTION_BALANCE_AND_ASSURANCE_MODES.md",
    "references/GPT_RUNTIME_PROFILE.md",
    "references/INDEPENDENT_FRAMEWORK_AUDITOR_IMPROVER.md",
    "references/SOURCE_MAP.md",
    "references/WEB_WORK_NATIVE_SUBAGENT_ADAPTER.md",
    "scripts/validate_package.py",
    *KERNEL_LIMITS,
    *VERSION_FIELDS,
    *CSV_HEADERS,
)
REQUIRED_CASE_IDS = {
    *(f"UPE-5603-{case:02d}" for case in range(1, 25)),
    *(f"UPE-5604-{case:02d}" for case in range(25, 33)),
    "UPE-600-01",
    "UPE-600-02",
    "UPE-600-03",
}
KERNEL_INVARIANTS = (
    "is not completion when the surface can write",
    "Do not re-ask for what the run already allows",
    "FULL_LOOP` is never selected automatically",
    "Formal release under `AUTO` uses `INDEPENDENT_ONCE`",
    "blocks only dependent claims, actions, or release status",
)
RELEASE_PATTERNS = re.compile(r"`((?:references|assets|evals|scripts)/[A-Za-z0-9_./-]+)`")


def text_at(root: Path, relative: str) -> str:
    return (root / relative).read_text(encoding="utf-8")


def load_yaml(root: Path, relative: str) -> dict:
    result = yaml.safe_load(text_at(root, relative))
    if not isinstance(result, dict):
        raise ValueError("expected a YAML mapping")
    return result


def validate_metadata(root: Path, skill: str, errors: list[str]) -> None:
    frontmatter = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
    if frontmatter is None:
        errors.append("SKILL.md frontmatter is missing")
    else:
        data = yaml.safe_load(frontmatter[1])
        if not isinstance(data, dict) or set(data) != {"name", "description"}:
            errors.append("SKILL.md frontmatter must contain name and description")
        else:
            if data["name"] != SKILL_NAME:
                errors.append(f"SKILL.md name must remain {SKILL_NAME}")
            description = data["description"]
            if not isinstance(description, str) or len(description) > 1024:
                errors.append("SKILL.md description must be text within 1,024 characters")
            elif "Do not trigger" not in description or f"${SKILL_NAME}" not in description:
                errors.append("SKILL.md description is missing a non-trigger or compatibility invocation")

    metadata = load_yaml(root, "agents/openai.yaml")
    interface = metadata["interface"]
    if f"${SKILL_NAME}" not in interface["default_prompt"]:
        errors.append("agents/openai.yaml default_prompt lost the compatibility invocation")
    if VERSION.split(".")[0] not in interface["display_name"]:
        errors.append("agents/openai.yaml display name has the wrong major version")
    for icon in ("icon_small", "icon_large"):
        if not (root / interface[icon]).is_file():
            errors.append(f"agents/openai.yaml {icon} is missing")


def validate_evals(root: Path, errors: list[str]) -> None:
    for relative, fields in VERSION_FIELDS.items():
        value = load_yaml(root, relative)
        for field in fields:
            value = value[field]
        if str(value) != VERSION:
            errors.append(f"active version mismatch: {relative}")
    for relative, header in CSV_HEADERS.items():
        with (root / relative).open(newline="", encoding="utf-8") as handle:
            rows = list(csv.reader(handle))
        if not rows or rows[0] != header or any(len(row) != len(header) for row in rows):
            errors.append(f"CSV schema mismatch: {relative}")
    cases = load_yaml(root, "evals/acceptance_cases.yaml")["cases"]
    ids = [case["id"] for case in cases]
    if len(ids) != len(set(ids)):
        errors.append("duplicate acceptance case ID")
    missing = REQUIRED_CASE_IDS.difference(ids)
    if missing:
        errors.append(f"missing acceptance cases: {', '.join(sorted(missing))}")


def validate(root: Path) -> list[str]:
    errors = [f"missing skill file: {relative}" for relative in REQUIRED if not (root / relative).is_file()]
    if errors:
        return errors

    skill = text_at(root, "SKILL.md")
    try:
        validate_metadata(root, skill, errors)
        validate_evals(root, errors)
    except (ValueError, KeyError, TypeError, yaml.YAMLError) as error:
        errors.append(f"invalid package metadata: {error}")

    for relative in ("SKILL.md", FULL_REFERENCE, *KERNEL_LIMITS):
        text = text_at(root, relative)
        if relative != "SKILL.md" and f"v{VERSION}" not in text.partition("\n")[0]:
            errors.append(f"missing version in title: {relative}")
        for reference in RELEASE_PATTERNS.findall(text):
            if not (root / reference).is_file():
                errors.append(f"{relative} references missing file: {reference}")
    if f"# UPE v{VERSION}" not in skill or FULL_REFERENCE not in skill:
        errors.append("SKILL.md is missing the current framework heading or Full Reference")
    for relative, limit in KERNEL_LIMITS.items():
        text = text_at(root, relative).rstrip("\n")
        if len(text) > limit:
            errors.append(f"{relative} exceeds {limit} characters")
        for invariant in KERNEL_INVARIANTS:
            if invariant not in text:
                errors.append(f"missing invariant in {relative}: {invariant}")
    return errors


def main(path: Path) -> int:
    root = path if (path / "SKILL.md").is_file() else path / "skill" / SKILL_NAME
    errors = validate(root)
    for error in errors:
        print(f"FAIL {error}")
    if errors:
        return 1
    cases = load_yaml(root, "evals/acceptance_cases.yaml")["cases"]
    print(f"PASS version {VERSION}; {len(REQUIRED)} required files; {len(cases)} declared acceptance cases")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()))
