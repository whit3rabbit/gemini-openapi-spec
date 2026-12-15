"""Tests for the Markdoc docs parsers in _gemini_common."""

from _gemini_common import (
    DocOperation,
    parse_all_methods_markdown,
    parse_batch_guide_markdown,
    parse_file_search_stores_reference_markdown,
    parse_files_guide_markdown,
    parse_generate_content_reference_markdown,
    path_shape,
    slugify_resource,
    build_operation_id,
    canonical_operation_key,
)


def _row(title: str, href: str, method: str, path: str, description: str) -> str:
    css = {"GET": "http-get", "POST": "http-post", "PUT": "http-put"}.get(method, "http-x")
    return (
        f"  * [{title}]({href})\n"
        f'  *     {{% mark class="{css}" %}}{{% icon name="north_east" /%}}`{method}`'
        f"{{% /mark %}} `{path}`\n"
        "\n"
        f"    {description}\n"
        "\n"
        "\n"
        "  ---\n"
        "\n"
    )


def _table(*rows: str) -> str:
    return (
        "## Section  {% id=\"section\" %}\n\n{% table %}\n  * Method\n  * HTTP request\n\n  ---\n\n"
        + "".join(rows)
        + "{% /table %}\n"
    )


class TestPathShape:
    def test_ignores_parameter_names(self):
        assert path_shape("/v1beta/batches/{generateContentBatch}:cancel") == "/v1beta/batches/{}:cancel"
        assert path_shape("/v1beta/batches/{batch}:cancel") == "/v1beta/batches/{}:cancel"


class TestParseAllMethodsMarkdown:
    def test_known_operation_keeps_canonical_identity(self):
        md = _table(
            _row(
                "Generating content",
                "/api-reference/generate-content/generate-content",
                "POST",
                "/v1beta/models/{model}:generateContent",
                "Generates a model response given an input\n    [`GenerateContentRequest`](/x#y).",
            )
        )
        ops = parse_all_methods_markdown(md)
        assert len(ops) == 1
        op = ops[0]
        assert op.resource == "v1beta.models"
        assert op.name == "generateContent"
        assert op.method == "POST"
        assert op.raw_path == "/v1beta/{model=models/*}:generateContent"
        assert op.normalized_path == "/v1beta/models/{model}:generateContent"
        assert op.description == "Generates a model response given an input GenerateContentRequest."

    def test_known_operation_with_renamed_parameter(self):
        md = _table(
            _row(
                "Cancelling a batch",
                "/api-reference/batch-api/cancel",
                "POST",
                "/v1beta/batches/{generateContentBatch}:cancel",
                "Starts asynchronous cancellation.",
            )
        )
        (op,) = parse_all_methods_markdown(md)
        assert (op.resource, op.name) == ("v1beta.batches", "cancel")
        assert op.normalized_path == "/v1beta/batches/{batch}:cancel"

    def test_new_operation_derives_identity(self):
        md = _table(
            _row("Creating a voice", "/api-reference/voices/create-voice", "POST", "/v1beta/voices", "Creates a voice."),
            _row(
                "Uploading an environment file",
                "/api-reference/environments/start-environment-file-upload",
                "PUT",
                "/upload/v1beta/environments/{environment}/files/{path}",
                "Starts an upload.",
            ),
        )
        voice, upload = parse_all_methods_markdown(md)
        assert (voice.resource, voice.name, voice.raw_path) == ("v1beta.voices", "CreateVoice", "/v1beta/voices")
        assert (upload.resource, upload.name, upload.method) == (
            "v1beta.environments",
            "StartEnvironmentFileUpload",
            "PUT",
        )

    def test_duplicate_listing_is_deduplicated(self):
        row = _row(
            "Async batch embedding",
            "/api-reference/embeddings/async-batch-embed-content",
            "POST",
            "/v1beta/models/{model}:asyncBatchEmbedContent",
            "Enqueues a batch.",
        )
        assert len(parse_all_methods_markdown(_table(row) + _table(row))) == 1

    def test_no_table_rows(self):
        assert parse_all_methods_markdown("# All methods\n\nNothing here.") == []


def _html_row(title: str, href: str, method: str, path: str, description: str, cell: str = "td") -> str:
    return (
        "<tr>\n"
        f"<{cell}>\n\n[{title}]({href})\n\n</{cell}>\n"
        f"<{cell}>\n\n`{method}` `{path}`\n\n{description}\n\n</{cell}>\n"
        "</tr>\n"
    )


def _html_table(*rows: str) -> str:
    return (
        "## Section {#section}\n\n<table>\n<thead>\n<tr>\n<th>\n\nMethod\n\n</th>\n<th>\n\n"
        "HTTP request\n\n</th>\n</tr>\n</thead>\n<tbody>\n"
        + "".join(rows)
        + "</tbody>\n</table>\n"
    )


class TestParseAllMethodsHtmlTable:
    """The docs site switched from Markdoc tables to HTML tables in December 2026."""

    def test_parses_rows_including_th_cells(self):
        md = _html_table(
            _html_row(
                "Creating an interaction",
                "/api-reference/interactions-api/create-interaction",
                "POST",
                "/v1beta/interactions",
                "Creates a new interaction.",
                cell="th",
            ),
            _html_row(
                "Getting an interaction",
                "/api-reference/interactions-api/get-interaction-by-id",
                "GET",
                "/v1beta/interactions/{id}",
                "Retrieves the full details of a single interaction based on its `Interaction.id`.",
            ),
        )
        create, get = parse_all_methods_markdown(md)
        assert (create.method, create.raw_path, create.description) == (
            "POST",
            "/v1beta/interactions",
            "Creates a new interaction.",
        )
        assert get.method == "GET"
        # The description stops at the closing cell tag; no HTML leaks in.
        assert get.description == "Retrieves the full details of a single interaction based on its Interaction.id."

    def test_header_row_is_not_an_operation(self):
        assert parse_all_methods_markdown(_html_table()) == []

    def test_matches_markdoc_output(self):
        args = (
            "Async batch embedding",
            "/api-reference/embeddings/async-batch-embed-content",
            "POST",
            "/v1beta/models/{model}:asyncBatchEmbedContent",
            "Enqueues a batch.",
        )
        assert parse_all_methods_markdown(_html_table(_html_row(*args))) == parse_all_methods_markdown(
            _table(_row(*args))
        )


class TestParseFilesGuideMarkdown:
    def test_detects_upload_alias(self):
        md = '  curl "https://generativelanguage.googleapis.com/upload/v1beta/files" \\\n'
        result = parse_files_guide_markdown(md)
        assert len(result["documented_aliases"]) == 1
        assert result["documented_aliases"][0]["path"] == "/upload/v1beta/files"

    def test_no_upload_alias(self):
        result = parse_files_guide_markdown("No upload info here")
        assert result["documented_aliases"] == []

    def test_download_policy(self):
        result = parse_files_guide_markdown("Note: you can't download the files using the API.")
        assert result["download_policy"]["download_allowed"] is False


class TestParseBatchGuideMarkdown:
    def test_detects_download_route(self):
        md = (
            "  curl https://generativelanguage.googleapis.com/download/v1beta/"
            "$responses_file_name:download?alt=media \\\n"
        )
        result = parse_batch_guide_markdown(md)
        assert len(result["documented_operations"]) == 1
        op = result["documented_operations"][0]
        assert op["method"] == "GET"
        assert op["normalized_path"] == "/download/v1beta/files/{file}:download"

    def test_no_download_route(self):
        result = parse_batch_guide_markdown("Some batch info")
        assert result["documented_operations"] == []
        assert result["questionable_examples"] == []

    def test_delete_alias(self):
        md = "curl https://generativelanguage.googleapis.com/v1beta/$BATCH_NAME:delete"
        result = parse_batch_guide_markdown(md)
        assert result["questionable_examples"][0]["kind"] == "batch_delete_alias"


class TestParseGenerateContentReferenceMarkdown:
    STREAM_PAGE = (
        "# Streaming generated content\n\nGenerates a [streamed\nresponse](/docs/x)\nfrom the model.\n\n"
        "## Parameters  {% id=\"parameters\" %}\n\n"
        'curl "https://x/v1beta/models/m:streamGenerateContent?alt=sse&key=K"\n\n'
        "## Response  {% id=\"response\" %}\n\n"
        "  **candidates**: `array`\n\n  **promptFeedback**: `PromptFeedback`\n"
    )

    def test_stream_evidence(self):
        result = parse_generate_content_reference_markdown("", self.STREAM_PAGE)
        evidence = result["stream_generate_content"]
        assert evidence["alt_sse_evidence"] == "alt=sse"
        assert evidence["event_stream_response_evidence"]

    def test_missing_stream_evidence(self):
        result = parse_generate_content_reference_markdown("", "# Streaming\n")
        evidence = result["stream_generate_content"]
        assert evidence["alt_sse_evidence"] is None
        assert evidence["event_stream_response_evidence"] is None


class TestParseFileSearchStoresReferenceMarkdown:
    def test_upload_alias(self):
        md = "POST https://generativelanguage.googleapis.com/upload/v1beta/fileSearchStores/{fileSearchStore}:uploadToFileSearchStore"
        result = parse_file_search_stores_reference_markdown(md)
        assert result["documented_aliases"][0]["method"] == "POST"

    def test_no_upload_alias(self):
        assert parse_file_search_stores_reference_markdown("")["documented_aliases"] == []


class TestHelperFunctions:
    def test_slugify_resource(self):
        assert slugify_resource("v1beta.models") == "v1beta_models"

    def test_build_operation_id(self):
        op = DocOperation(
            resource="v1beta.models",
            name="generateContent",
            method="POST",
            raw_path="/v1beta/{model=models/*}:generateContent",
            normalized_path="/v1beta/models/{model}:generateContent",
            description="",
            path_parameters=[],
        )
        assert build_operation_id(op) == "v1beta_models_generateContent"

    def test_canonical_operation_key(self):
        assert canonical_operation_key("post", "/v1beta/files") == "POST /v1beta/files"
