#!/usr/bin/env python3

from __future__ import annotations

import json
import re
import subprocess
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from doc_operation_identities import KNOWN_DOC_OPERATION_IDENTITIES

ROOT = Path(__file__).resolve().parent.parent
SOURCES_DIR = ROOT / "sources"
DOCS_DIR = SOURCES_DIR / "docs"
DISCOVERY_DIR = SOURCES_DIR / "discovery"
REPORTS_DIR = ROOT / "reports"
OPENAPI_DIR = ROOT / "openapi"
OPENAI_DIR = SOURCES_DIR / "openai"

DISCOVERY_URL = "https://generativelanguage.googleapis.com/$discovery/OPENAPI3_0"
# The Gemini API docs moved from ai.google.dev to aistudio.google.com in
# November 2026. Pages are fetched as Markdoc (see `fetch_text`).
DOCS_BASE_URL = "https://aistudio.google.com"
ALL_METHODS_URL = f"{DOCS_BASE_URL}/api-reference/all-methods"
FILES_GUIDE_URL = f"{DOCS_BASE_URL}/docs/files"
BATCH_GUIDE_URL = f"{DOCS_BASE_URL}/docs/batch-api"
MODELS_REF_URL = f"{DOCS_BASE_URL}/api-reference/models"
TOKENS_REF_URL = f"{DOCS_BASE_URL}/api-reference/tokens"
GENERATE_CONTENT_REF_URL = f"{DOCS_BASE_URL}/api-reference/generate-content"
STREAM_GENERATE_CONTENT_REF_URL = (
    f"{DOCS_BASE_URL}/api-reference/generate-content/stream-generate-content"
)
FILE_SEARCH_STORES_REF_URL = f"{DOCS_BASE_URL}/api-reference/file-search/file-search-stores"
FILE_SEARCH_DOCUMENTS_REF_URL = f"{DOCS_BASE_URL}/api-reference/file-search/documents"
OPENAI_COMPAT_URL = f"{DOCS_BASE_URL}/docs/openai"
OPENAI_UPSTREAM_SPEC_URL = (
    "https://raw.githubusercontent.com/openai/openai-openapi/manual_spec/openapi.yaml"
)


@dataclass(frozen=True)
class DocOperation:
    resource: str
    name: str
    method: str
    raw_path: str
    normalized_path: str
    description: str
    path_parameters: list[dict[str, str]]

    def to_json(self) -> dict[str, Any]:
        return {
            "resource": self.resource,
            "name": self.name,
            "method": self.method,
            "raw_path": self.raw_path,
            "normalized_path": self.normalized_path,
            "description": self.description,
            "path_parameters": self.path_parameters,
        }


def ensure_dirs() -> None:
    for path in (DOCS_DIR, DISCOVERY_DIR, REPORTS_DIR, OPENAPI_DIR, OPENAI_DIR):
        path.mkdir(parents=True, exist_ok=True)


def fetch_text(url: str, accept: str = "text/markdown") -> str:
    """Fetch a page as text.

    The docs site content-negotiates: browsers get a JavaScript app, while
    `Accept: text/markdown` returns the page source as Markdoc, which is what
    the docs parsers expect.
    """
    request = urllib.request.Request(
        url,
        headers={"Accept": accept, "User-Agent": "gemini-openapi-spec-sync"},
    )
    with urllib.request.urlopen(request) as response:
        return response.read().decode("utf-8", "replace")


def fetch_json(url: str) -> dict[str, Any]:
    with urllib.request.urlopen(url) as response:
        return json.load(response)


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def slugify_resource(resource: str) -> str:
    return resource.replace(".", "_")


def singularize(value: str) -> str:
    """Naive English singularization for Google API collection names."""
    if value.endswith("ies") and len(value) > 3:
        return value[:-3] + "y"
    for suffix in ("ches", "shes", "xes", "zes", "ses"):
        if value.endswith(suffix) and len(value) > len(suffix):
            return value[: -2]
    if value.endswith("s") and not value.endswith("ss") and len(value) > 1:
        return value[:-1]
    return value


def normalize_google_path(path: str) -> tuple[str, list[dict[str, str]]]:
    parameters: list[dict[str, str]] = []

    def sanitize(value: str) -> str:
        sanitized = re.sub(r"[^A-Za-z0-9_]+", "_", value).strip("_")
        return sanitized or "param"

    def replace(match: re.Match[str]) -> str:
        token = match.group(1)
        if "=" in token:
            name, pattern = token.split("=", 1)
        else:
            name, pattern = token, ""
        if not pattern:
            openapi_name = sanitize(name)
            parameters.append(
                {
                    "name": name,
                    "pattern": pattern,
                    "openapi_name": openapi_name,
                    "binding_token": token,
                }
            )
            return "{" + openapi_name + "}"

        pattern_segments = [segment for segment in pattern.split("/") if segment]
        if not pattern_segments:
            openapi_name = sanitize(name)
            parameters.append(
                {
                    "name": name,
                    "pattern": pattern,
                    "openapi_name": openapi_name,
                    "binding_token": token,
                }
            )
            return "{" + openapi_name + "}"

        rebuilt_segments: list[str] = []
        literal_segments: list[str] = []
        wildcard_name_counts: dict[str, int] = {}

        for segment in pattern_segments:
            if segment in {"*", "**"}:
                context = literal_segments[-1] if literal_segments else name
                base_name = sanitize(singularize(context))
                occurrence = wildcard_name_counts.get(base_name, 0) + 1
                wildcard_name_counts[base_name] = occurrence
                openapi_name = base_name if occurrence == 1 else f"{base_name}_{occurrence}"
                # Per-wildcard segment pattern (e.g. "documents/*") so
                # descriptions can reference the specific collection.
                segment_pattern = f"{context}/{segment}"
                parameters.append(
                    {
                        "name": name,
                        "pattern": pattern,
                        "segment_pattern": segment_pattern,
                        "openapi_name": openapi_name,
                        "binding_token": token,
                    }
                )
                rebuilt_segments.append("{" + openapi_name + "}")
                continue

            literal_segments.append(segment)
            rebuilt_segments.append(segment)

        if not wildcard_name_counts:
            return "/".join(rebuilt_segments)

        return "/".join(rebuilt_segments)

    normalized = re.sub(r"\{([^}]+)\}", replace, path)
    return normalized, parameters


_METHOD_PATH_RE = re.compile(
    r"`(?P<method>GET|POST|PUT|PATCH|DELETE)`.*?`(?:https://generativelanguage\.googleapis\.com)?(?P<path>/[^`\s]+)`"
)
# A method title link on its own line. Markdoc tables prefix it with `* `;
# HTML tables (served since December 2026) put it bare inside a <td>/<th>.
_TABLE_LINK_RE = re.compile(r"^\s*(?:\*\s+)?\[(?P<title>[^\]]+)\]\((?P<href>[^)\s]+)\)\s*$")
# Structural lines of an HTML table that carry no cell content.
_HTML_TABLE_TAG_RE = re.compile(r"^\s*</?(?:table|thead|tbody|tr|td|th)>\s*$")
_MARKDOC_TAG_RE = re.compile(r"\{%.*?%\}")
_MARKDOWN_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
_LAST_UPDATED_RE = re.compile(r"Last updated \d{4}-\d{2}-\d{2} UTC\.")


def _strip_markdown_inline(text: str) -> str:
    """Reduce a Markdoc/markdown fragment to its plain text."""
    text = _MARKDOC_TAG_RE.sub("", text)
    text = _MARKDOWN_LINK_RE.sub(r"\1", text)
    text = text.replace("`", "").replace("**", "")
    return re.sub(r"\s+", " ", text).strip()


def path_shape(path: str) -> str:
    """Replace every `{...}` path parameter with `{}` so naming does not matter."""
    return re.sub(r"\{[^}]*\}", "{}", path)


def _derive_resource(path: str) -> str:
    segments = [segment for segment in path.split("/") if segment]
    if segments and segments[0] in {"upload", "download"}:
        segments = segments[1:]
    version = segments[0] if segments else "v1beta"
    collection = segments[1].split(":", 1)[0] if len(segments) > 1 else "root"
    return f"{version}.{collection}"


def _derive_method_name(href: str, title: str) -> str:
    slug = href.rstrip("/").rsplit("/", 1)[-1].split("#", 1)[0]
    words = re.findall(r"[A-Za-z0-9]+", slug) or re.findall(r"[A-Za-z0-9]+", title)
    return "".join(word[:1].upper() + word[1:] for word in words)


def parse_all_methods_markdown(markdown: str) -> list[DocOperation]:
    """Parse the all-methods page served by aistudio.google.com.

    Each method is a table row: a `[Title](/api-reference/...)` line, then a
    line carrying the HTTP method and path in backticks, then a description.
    Two table syntaxes are accepted. Markdoc rows (`* [Title](...)`) end at the
    `---` separator or `{% /table %}`. HTML rows put each cell in `<td>`/`<th>`
    and the description ends at the closing cell tag.
    """
    lines = markdown.splitlines()
    operations: list[DocOperation] = []
    seen: set[tuple[str, str]] = set()
    index = 0

    while index < len(lines):
        link = _TABLE_LINK_RE.match(lines[index])
        if not link:
            index += 1
            continue
        probe = index + 1
        # Skip blank lines and, in HTML tables, the `</td>` `<td>` between cells.
        while probe < len(lines) and (
            not lines[probe].strip() or _HTML_TABLE_TAG_RE.match(lines[probe])
        ):
            probe += 1
        match = _METHOD_PATH_RE.search(lines[probe]) if probe < len(lines) else None
        if not match:
            index += 1
            continue

        description_lines: list[str] = []
        cursor = probe + 1
        while cursor < len(lines):
            stripped = lines[cursor].strip()
            if (
                stripped == "---"
                or stripped.startswith("{% /table")
                or _HTML_TABLE_TAG_RE.match(stripped)
                or _TABLE_LINK_RE.match(lines[cursor])
            ):
                break
            description_lines.append(stripped)
            cursor += 1
        index = cursor

        method = match.group("method")
        documented_path = match.group("path")
        key = (method, path_shape(documented_path))
        if key in seen:
            # The page lists some methods under more than one heading.
            continue
        seen.add(key)

        identity = KNOWN_DOC_OPERATION_IDENTITIES.get(key)
        if identity:
            resource, name, raw_path = identity
        else:
            resource = _derive_resource(documented_path)
            name = _derive_method_name(link.group("href"), link.group("title"))
            raw_path = documented_path
        normalized_path, parameters = normalize_google_path(raw_path)
        operations.append(
            DocOperation(
                resource=resource,
                name=name,
                method=method,
                raw_path=raw_path,
                normalized_path=normalized_path,
                description=_strip_markdown_inline(" ".join(description_lines)),
                path_parameters=parameters,
            )
        )

    return operations


def _find_last_updated(markdown: str) -> str | None:
    match = _LAST_UPDATED_RE.search(markdown)
    return match.group(0) if match else None


def parse_files_guide_markdown(markdown: str) -> dict[str, Any]:
    upload_match = re.search(r"(?P<path>/upload/v1beta/files)\b", markdown)
    upload_aliases: list[dict[str, str]] = []
    if upload_match:
        upload_aliases.append(
            {
                "path": upload_match.group("path"),
                "evidence": upload_match.group(0),
            }
        )

    download_evidence = next(
        (
            line.strip()
            for line in markdown.splitlines()
            if "can't download the files" in line
        ),
        None,
    )

    return {
        "source": FILES_GUIDE_URL,
        "documented_aliases": upload_aliases,
        "download_policy": {
            "download_allowed": False if download_evidence else None,
            "evidence": download_evidence,
        },
    }


def parse_batch_guide_markdown(markdown: str) -> dict[str, Any]:
    documented_operations: list[dict[str, Any]] = []

    download_match = re.search(
        r"https://generativelanguage\.googleapis\.com"
        r"(?P<evidence>/download/v1beta/\$responses_file_name:download\?alt=media)",
        markdown,
    )
    if download_match:
        documented_operations.append(
            {
                "method": "GET",
                "normalized_path": "/download/v1beta/files/{file}:download",
                "query_parameters": [
                    {
                        "name": "alt",
                        "required": True,
                        "schema": {"type": "string", "enum": ["media"]},
                    }
                ],
                "response_content_type": "application/octet-stream",
                "evidence": download_match.group("evidence"),
                "notes": (
                    "Batch results download for generated response files. The guide uses "
                    "`$responses_file_name`, whose value is a file resource name."
                ),
            }
        )

    delete_alias_match = re.search(
        r"https://generativelanguage\.googleapis\.com(?P<evidence>/v1beta/\$BATCH_NAME:delete)",
        markdown,
    )

    return {
        "source": BATCH_GUIDE_URL,
        "documented_operations": documented_operations,
        "questionable_examples": (
            [
                {
                    "kind": "batch_delete_alias",
                    "evidence": delete_alias_match.group("evidence"),
                    "notes": (
                        "The Batch guide shows a `:delete` REST example, while the API "
                        "reference lists `DELETE /v1beta/batches/{batch}`."
                    ),
                }
            ]
            if delete_alias_match
            else []
        ),
    }


def parse_models_reference_markdown(markdown: str) -> dict[str, Any]:
    return {
        "source": MODELS_REF_URL,
        "last_updated": _find_last_updated(markdown),
    }


def parse_tokens_reference_markdown(markdown: str) -> dict[str, Any]:
    return {
        "source": TOKENS_REF_URL,
        "last_updated": _find_last_updated(markdown),
    }


def _markdown_section(markdown: str, heading: str) -> str:
    """Return the text under a `## heading` up to the next `## ` heading."""
    match = re.search(rf"^## {re.escape(heading)}\b.*$", markdown, flags=re.MULTILINE)
    if not match:
        return ""
    rest = markdown[match.end():]
    next_heading = re.search(r"^## ", rest, flags=re.MULTILINE)
    return rest[: next_heading.start()] if next_heading else rest


def parse_generate_content_reference_markdown(
    index_markdown: str, stream_markdown: str
) -> dict[str, Any]:
    """Collect streaming evidence from the Generate Content reference pages.

    The method details for `streamGenerateContent` live on their own page:
    its intro says it generates a streamed response, its Response section
    lists the `GenerateContentResponse` fields, and its REST examples call
    `streamGenerateContent?alt=sse`.
    """
    stream_response_evidence = None
    intro = _strip_markdown_inline(stream_markdown.split("## Parameters", 1)[0])
    response_section = _markdown_section(stream_markdown, "Response")
    if (
        "Generates a streamed response" in intro
        and "**candidates**" in response_section
        and "**promptFeedback**" in response_section
    ):
        stream_response_evidence = (
            "streamGenerateContent generates a streamed response whose items carry "
            "GenerateContentResponse fields (candidates, promptFeedback)"
        )
    alt_sse_evidence = (
        "alt=sse"
        if "streamGenerateContent?alt=sse" in stream_markdown
        or "streamGenerateContent?alt=sse" in index_markdown
        else None
    )
    return {
        "source": GENERATE_CONTENT_REF_URL,
        "stream_source": STREAM_GENERATE_CONTENT_REF_URL,
        "last_updated": _find_last_updated(index_markdown),
        "stream_generate_content": {
            "event_stream_response_evidence": stream_response_evidence,
            "alt_sse_evidence": alt_sse_evidence,
        },
    }


def parse_file_search_stores_reference_markdown(markdown: str) -> dict[str, Any]:
    upload_aliases: list[dict[str, str]] = []
    match = re.search(
        r"/upload/v1beta/fileSearchStores/\{[^}]+\}:uploadToFileSearchStore"
        r"|/api/rest/v1beta/media/uploadToFileSearchStore",
        markdown,
    )
    if match:
        upload_aliases.append(
            {
                "raw_path": "/upload/v1beta/{fileSearchStoreName=fileSearchStores/*}:uploadToFileSearchStore",
                "normalized_path": "/upload/v1beta/fileSearchStores/{fileSearchStore}:uploadToFileSearchStore",
                "method": "POST",
                "evidence": match.group(0),
            }
        )

    return {
        "source": FILE_SEARCH_STORES_REF_URL,
        "documented_aliases": upload_aliases,
    }


def parse_file_search_documents_reference_markdown(markdown: str) -> dict[str, Any]:
    return {
        "source": FILE_SEARCH_DOCUMENTS_REF_URL,
        "documented_aliases": [],
        "last_updated": _find_last_updated(markdown),
    }


def load_doc_operations() -> list[DocOperation]:
    payload = read_json(DOCS_DIR / "all-methods.json")
    return [
        DocOperation(
            resource=item["resource"],
            name=item["name"],
            method=item["method"],
            raw_path=item["raw_path"],
            normalized_path=item["normalized_path"],
            description=item["description"],
            path_parameters=item["path_parameters"],
        )
        for item in payload["operations"]
    ]


def load_files_guide_evidence() -> dict[str, Any]:
    return read_json(DOCS_DIR / "files-guide.json")


def load_batch_guide_evidence() -> dict[str, Any]:
    return read_json(DOCS_DIR / "batch-guide.json")


def load_generate_content_reference_evidence() -> dict[str, Any]:
    return read_json(DOCS_DIR / "generate-content-reference.json")


def load_file_search_stores_reference_evidence() -> dict[str, Any]:
    return read_json(DOCS_DIR / "file-search-stores-reference.json")


def build_operation_id(operation: DocOperation) -> str:
    resource = slugify_resource(operation.resource)
    return f"{resource}_{operation.name}"


def canonical_operation_key(method: str, path: str) -> str:
    return f"{method.upper()} {path}"


def load_yaml_via_ruby(path: Path) -> Any:
    ruby_program = """
require 'json'
require 'yaml'
payload = YAML.safe_load(File.read(ARGV[0]), aliases: true)
puts JSON.generate(payload)
"""
    result = subprocess.run(
        ["ruby", "-e", ruby_program, str(path)],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)
