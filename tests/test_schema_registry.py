"""Tests for native_schema_registry.py."""

from native_schema_registry import build_native_components, selected_native_operation_keys


class TestBuildNativeComponents:
    def test_returns_dict(self):
        components = build_native_components()
        assert isinstance(components, dict)

    def test_has_core_schemas(self):
        components = build_native_components()
        expected = [
            "Content",
            "Part",
            "GenerateContentRequest",
            "GenerateContentResponse",
            "GenerateContentCandidate",
            "CachedContent",
            "File",
            "EmbedContentRequest",
            "EmbedContentResponse",
        ]
        for name in expected:
            assert name in components, f"Missing schema: {name}"

    def test_generation_config_response_schema_refs_api_schema(self):
        components = build_native_components()
        gen_config = components["GenerationConfig"]
        assert gen_config["properties"]["responseSchema"] == {
            "$ref": "#/components/schemas/ApiSchema"
        }

    def test_no_empty_schemas(self):
        """Every schema should have at least a type or $ref or oneOf."""
        components = build_native_components()
        for name, schema in components.items():
            has_structure = any(
                key in schema
                for key in ("type", "$ref", "oneOf", "anyOf", "allOf", "enum")
            )
            assert has_structure, f"Schema {name} has no structural definition"

    def test_ref_targets_exist(self):
        """All $ref targets within schemas should reference existing components."""
        components = build_native_components()
        prefix = "#/components/schemas/"

        def collect_refs(obj):
            refs = []
            if isinstance(obj, dict):
                if "$ref" in obj:
                    refs.append(obj["$ref"])
                for v in obj.values():
                    refs.extend(collect_refs(v))
            elif isinstance(obj, list):
                for item in obj:
                    refs.extend(collect_refs(item))
            return refs

        all_refs = collect_refs(components)
        for ref in all_refs:
            assert ref.startswith(prefix), f"Unexpected $ref format: {ref}"
            target = ref[len(prefix):]
            assert target in components, f"Dangling $ref: {ref}"


class TestSelectedNativeOperationKeys:
    def test_is_nonempty_set(self):
        keys = selected_native_operation_keys()
        assert isinstance(keys, set)
        assert len(keys) > 0

    def test_keys_are_2_tuples(self):
        """Each key is (method, normalized_path)."""
        for key in selected_native_operation_keys():
            assert isinstance(key, tuple), f"Expected tuple, got {type(key)}"
            assert len(key) == 2, f"Expected 2-tuple, got {len(key)}-tuple: {key}"

    def test_keys_have_valid_methods(self):
        valid_methods = {"GET", "POST", "PATCH", "DELETE", "PUT"}
        for method, path in selected_native_operation_keys():
            assert method in valid_methods, f"Invalid method {method} in key"


class TestAgentTemplateOperations:
    """Agent templates and agent update, added to the all-methods index in December 2026."""

    NEW_OPERATIONS = [
        ("POST", "/v1beta/agents/templates", "CreateAgentTemplate", "/v1beta/agents/templates"),
        ("GET", "/v1beta/agents/templates", "ListAgentTemplates", "/v1beta/agents/templates"),
        ("GET", "/v1beta/agents/templates/{templatesId}", "GetAgentTemplate", "/v1beta/agents/templates/{id}"),
        ("PATCH", "/v1beta/agents/templates/{templatesId}", "UpdateAgentTemplate", "/v1beta/agents/templates/{id}"),
        ("DELETE", "/v1beta/agents/templates/{templatesId}", "DeleteAgentTemplate", "/v1beta/agents/templates/{id}"),
        ("PATCH", "/v1beta/agents/{agentsId}", "UpdateAgent", "/v1beta/agents/{id}"),
    ]

    def test_identities_share_agent_path_parameter_name(self):
        # PATCH must land on the same `/v1beta/agents/{id}` path item as GET and
        # DELETE; a second `{agentsId}` path item fails Redocly no-identical-paths.
        from _gemini_common import path_shape
        from doc_operation_identities import KNOWN_DOC_OPERATION_IDENTITIES

        for method, documented, name, raw_path in self.NEW_OPERATIONS:
            assert KNOWN_DOC_OPERATION_IDENTITIES[(method, path_shape(documented))] == (
                "v1beta.agents",
                name,
                raw_path,
            )

    def test_overrides_assign_concrete_schemas(self):
        from types import SimpleNamespace

        from native_schema_registry import apply_native_operation_overrides

        components = build_native_components()
        for method, _documented, name, raw_path in self.NEW_OPERATIONS:
            operation = SimpleNamespace(resource="v1beta.agents", name=name, method=method, raw_path=raw_path)
            path_item, _ = apply_native_operation_overrides(operation, {"parameters": []})
            response = path_item["responses"]["200"]["content"]["application/json"]["schema"]["$ref"]
            assert not response.endswith("/GenericJsonObject"), name
            assert response.rsplit("/", 1)[-1] in components, name
            if method in {"POST", "PATCH"}:
                request = path_item["requestBody"]["content"]["application/json"]["schema"]["$ref"]
                assert request.rsplit("/", 1)[-1] in components, name

    def test_selected_keys_include_new_operations(self):
        keys = selected_native_operation_keys()
        for method, _documented, _name, raw_path in self.NEW_OPERATIONS:
            assert (method, raw_path) in keys

    def test_agent_schema_has_sdk_3_9_fields(self):
        agent = build_native_components()["Agent"]["properties"]
        for field in ("environment", "environment_id", "template"):
            assert field in agent


class TestInteractionCacheControl:
    """Request-level `cache_control`, added in python-genai 3.9.0."""

    def test_model_interaction_and_interaction_accept_cache_control(self):
        components = build_native_components()
        ref = {"$ref": "#/components/schemas/InteractionCacheControl"}
        assert components["CreateModelInteraction"]["properties"]["cache_control"] == ref
        assert components["Interaction"]["properties"]["cache_control"] == ref

    def test_cache_control_accepts_object_or_shorthand(self):
        schema = build_native_components()["InteractionCacheControl"]
        obj, shorthand = schema["oneOf"]
        assert obj["required"] == ["mode"]
        assert obj["properties"]["mode"]["enum"] == ["off"]
        assert shorthand == {"type": "string", "enum": ["off"]}
