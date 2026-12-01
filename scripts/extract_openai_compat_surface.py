#!/usr/bin/env python3

from __future__ import annotations

import re
from collections import OrderedDict

from _gemini_common import DOCS_DIR, REPORTS_DIR, write_json

HOST_PREFIX = "https://generativelanguage.googleapis.com/v1beta/openai"
URL_RE = re.compile(r"https://generativelanguage\.googleapis\.com/v1beta/openai(/[A-Za-z0-9_./{}:-]+)")
CURL_START_RE = re.compile(r"^\s*curl\b")


def normalize_path(path: str) -> str:
    path = path.rstrip("/") or path
    if path.startswith("/models/") and path != "/models":
        return "/models/{model}"
    if path.startswith("/videos/") and path != "/videos":
        return "/videos/{video_id}"
    return path


def curl_commands(markdown: str) -> list[str]:
    """Return each `curl` command in the page, joined across `\\` continuations."""
    lines = markdown.splitlines()
    commands: list[str] = []
    index = 0
    while index < len(lines):
        if not CURL_START_RE.match(lines[index]):
            index += 1
            continue
        parts = [lines[index].strip()]
        while parts[-1].endswith("\\") and index + 1 < len(lines):
            index += 1
            parts.append(lines[index].strip())
        commands.append(" ".join(part.rstrip("\\").strip() for part in parts))
        index += 1
    return commands


def detect_method(command: str) -> str:
    explicit = re.search(r"(?:^|\s)(?:-X|--request)\s+([A-Za-z]+)", command)
    if explicit:
        return explicit.group(1).upper()
    if re.search(r"(?:^|\s)(?:-d|--data(?:-raw|-binary)?|-F|--form)(?:\s|$)", command):
        return "POST"
    return "GET"


def main() -> None:
    markdown = (DOCS_DIR / "openai-compat.md").read_text(encoding="utf-8")

    explicit: OrderedDict[tuple[str, str], dict] = OrderedDict()
    for command in curl_commands(markdown):
        match = URL_RE.search(command)
        if not match:
            continue
        path = normalize_path(match.group(1))
        method = detect_method(command)
        explicit[(method, path)] = {
            "method": method,
            "path": path,
            "source_kind": "explicit_rest_example",
        }

    inferred = []
    sdk_checks = {
        "POST /batches": r"\bopenai_client\.batches\.create\(",
        "GET /batches/{batch_id}": r"\bclient\.batches\.retrieve\(",
    }
    for key, pattern in sdk_checks.items():
        if re.search(pattern, markdown):
            method, path = key.split(" ", 1)
            inferred.append(
                {
                    "method": method,
                    "path": path,
                    "source_kind": "sdk_example_inferred_from_openai_contract",
                    "note": (
                        "Mentioned by Google OpenAI compatibility SDK example. "
                        "The page does not show a raw REST curl example for this route."
                    ),
                }
            )

    payload = {
        "explicit_rest_operations": list(explicit.values()),
        "sdk_inferred_operations": inferred,
        "explicit_rest_count": len(explicit),
        "sdk_inferred_count": len(inferred),
    }
    write_json(REPORTS_DIR / "openai-compat-surface.json", payload)
    print(f"Saved OpenAI compatibility surface report to {REPORTS_DIR / 'openai-compat-surface.json'}")


if __name__ == "__main__":
    main()
