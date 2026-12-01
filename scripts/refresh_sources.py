#!/usr/bin/env python3

from __future__ import annotations

from _gemini_common import (
    ALL_METHODS_URL,
    BATCH_GUIDE_URL,
    DISCOVERY_URL,
    DISCOVERY_DIR,
    DOCS_DIR,
    GENERATE_CONTENT_REF_URL,
    FILE_SEARCH_DOCUMENTS_REF_URL,
    FILE_SEARCH_STORES_REF_URL,
    FILES_GUIDE_URL,
    MODELS_REF_URL,
    OPENAI_COMPAT_URL,
    OPENAI_DIR,
    OPENAI_UPSTREAM_SPEC_URL,
    STREAM_GENERATE_CONTENT_REF_URL,
    TOKENS_REF_URL,
    ensure_dirs,
    fetch_json,
    fetch_text,
    parse_all_methods_markdown,
    parse_batch_guide_markdown,
    parse_file_search_documents_reference_markdown,
    parse_file_search_stores_reference_markdown,
    parse_files_guide_markdown,
    parse_generate_content_reference_markdown,
    parse_models_reference_markdown,
    parse_tokens_reference_markdown,
    write_json,
)


def snapshot(name: str, url: str) -> str:
    """Fetch a docs page as Markdoc and save it under sources/docs/<name>.md."""
    markdown = fetch_text(url)
    path = DOCS_DIR / f"{name}.md"
    path.write_text(markdown, encoding="utf-8")
    print(f"Saved docs snapshot to {path}")
    return markdown


def main() -> None:
    ensure_dirs()

    discovery = fetch_json(DISCOVERY_URL)
    write_json(DISCOVERY_DIR / "openapi3_0.json", discovery)
    print(f"Saved discovery export to {DISCOVERY_DIR / 'openapi3_0.json'}")

    all_methods = snapshot("all-methods", ALL_METHODS_URL)
    operations = parse_all_methods_markdown(all_methods)
    if not operations:
        raise SystemExit(
            f"Parsed 0 operations from {ALL_METHODS_URL}; the page format has likely "
            "changed. Update parse_all_methods_markdown."
        )
    write_json(
        DOCS_DIR / "all-methods.json",
        {
            "source": ALL_METHODS_URL,
            "operation_count": len(operations),
            "operations": [operation.to_json() for operation in operations],
        },
    )
    print(f"Parsed {len(operations)} documented operations")

    write_json(
        DOCS_DIR / "files-guide.json",
        parse_files_guide_markdown(snapshot("files-guide", FILES_GUIDE_URL)),
    )
    write_json(
        DOCS_DIR / "batch-guide.json",
        parse_batch_guide_markdown(snapshot("batch-guide", BATCH_GUIDE_URL)),
    )
    write_json(
        DOCS_DIR / "models-reference.json",
        parse_models_reference_markdown(snapshot("models-reference", MODELS_REF_URL)),
    )
    write_json(
        DOCS_DIR / "tokens-reference.json",
        parse_tokens_reference_markdown(snapshot("tokens-reference", TOKENS_REF_URL)),
    )
    write_json(
        DOCS_DIR / "generate-content-reference.json",
        parse_generate_content_reference_markdown(
            snapshot("generate-content-reference", GENERATE_CONTENT_REF_URL),
            snapshot("stream-generate-content-reference", STREAM_GENERATE_CONTENT_REF_URL),
        ),
    )
    write_json(
        DOCS_DIR / "file-search-stores-reference.json",
        parse_file_search_stores_reference_markdown(
            snapshot("file-search-stores-reference", FILE_SEARCH_STORES_REF_URL)
        ),
    )
    write_json(
        DOCS_DIR / "file-search-documents-reference.json",
        parse_file_search_documents_reference_markdown(
            snapshot("file-search-documents-reference", FILE_SEARCH_DOCUMENTS_REF_URL)
        ),
    )
    snapshot("openai-compat", OPENAI_COMPAT_URL)

    openai_yaml = fetch_text(OPENAI_UPSTREAM_SPEC_URL, accept="*/*")
    (OPENAI_DIR / "openapi.yaml").write_text(openai_yaml, encoding="utf-8")
    print(f"Saved OpenAI upstream spec to {OPENAI_DIR / 'openapi.yaml'}")


if __name__ == "__main__":
    main()
