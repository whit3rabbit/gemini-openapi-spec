"""Stable identities for operations listed in the Gemini all-methods index.

Until November 2026 the all-methods page (ai.google.dev/api/all-methods) was
rendered from Google's REST discovery data. Each entry exposed the RPC resource
(`v1beta.models`), the RPC method name (`generateContent`) and the Google
binding template (`/v1beta/{model=models/*}:generateContent`). Operation IDs,
tags, and the hand-written schema overrides in `native_schema_registry.py` are
all keyed on that identity.

The docs then moved to aistudio.google.com and the page now lists only a
human-readable title and a concrete path (`/v1beta/models/{model}:generateContent`),
with path parameter names that no longer match the bindings. To keep the
generated spec stable, `parse_all_methods_markdown` maps every documented
`(HTTP method, path shape)` to the identity below. A path shape replaces every
`{...}` path parameter with `{}`, so it is independent of parameter naming.

Operations that are not in this table are new upstream; the parser derives an
identity for them from the path and the page's link slug.
"""

from __future__ import annotations

# (HTTP method, path shape) -> (resource, method name, Google raw path)
KNOWN_DOC_OPERATION_IDENTITIES: dict[tuple[str, str], tuple[str, str, str]] = {
    ("POST", "/v1beta/auth_tokens"): (
        "v1beta.auth_tokens",
        "create",
        "/v1beta/auth_tokens",
    ),
    ("POST", "/v1beta/batches/{}:cancel"): (
        "v1beta.batches",
        "cancel",
        "/v1beta/{name=batches/*}:cancel",
    ),
    ("DELETE", "/v1beta/batches/{}"): (
        "v1beta.batches",
        "delete",
        "/v1beta/{name=batches/*}",
    ),
    ("GET", "/v1beta/batches/{}"): (
        "v1beta.batches",
        "get",
        "/v1beta/{name=batches/*}",
    ),
    ("GET", "/v1beta/batches"): (
        "v1beta.batches",
        "list",
        "/v1beta/{name=batches}",
    ),
    ("PATCH", "/v1beta/batches/{}:updateEmbedContentBatch"): (
        "v1beta.batches",
        "updateEmbedContentBatch",
        "/v1beta/{embedContentBatch.name=batches/*}:updateEmbedContentBatch",
    ),
    ("PATCH", "/v1beta/batches/{}:updateGenerateContentBatch"): (
        "v1beta.batches",
        "updateGenerateContentBatch",
        "/v1beta/{generateContentBatch.name=batches/*}:updateGenerateContentBatch",
    ),
    ("POST", "/v1beta/cachedContents"): (
        "v1beta.cachedContents",
        "create",
        "/v1beta/cachedContents",
    ),
    ("DELETE", "/v1beta/cachedContents/{}"): (
        "v1beta.cachedContents",
        "delete",
        "/v1beta/{name=cachedContents/*}",
    ),
    ("GET", "/v1beta/cachedContents/{}"): (
        "v1beta.cachedContents",
        "get",
        "/v1beta/{name=cachedContents/*}",
    ),
    ("GET", "/v1beta/cachedContents"): (
        "v1beta.cachedContents",
        "list",
        "/v1beta/cachedContents",
    ),
    ("PATCH", "/v1beta/cachedContents/{}"): (
        "v1beta.cachedContents",
        "patch",
        "/v1beta/{cachedContent.name=cachedContents/*}",
    ),
    ("POST", "/v1beta/fileSearchStores"): (
        "v1beta.fileSearchStores",
        "create",
        "/v1beta/fileSearchStores",
    ),
    ("DELETE", "/v1beta/fileSearchStores/{}"): (
        "v1beta.fileSearchStores",
        "delete",
        "/v1beta/{name=fileSearchStores/*}",
    ),
    ("GET", "/v1beta/fileSearchStores/{}"): (
        "v1beta.fileSearchStores",
        "get",
        "/v1beta/{name=fileSearchStores/*}",
    ),
    ("POST", "/v1beta/fileSearchStores/{}:importFile"): (
        "v1beta.fileSearchStores",
        "importFile",
        "/v1beta/{fileSearchStoreName=fileSearchStores/*}:importFile",
    ),
    ("GET", "/v1beta/fileSearchStores"): (
        "v1beta.fileSearchStores",
        "list",
        "/v1beta/fileSearchStores",
    ),
    ("DELETE", "/v1beta/fileSearchStores/{}/documents/{}"): (
        "v1beta.fileSearchStores.documents",
        "delete",
        "/v1beta/{name=fileSearchStores/*/documents/*}",
    ),
    ("GET", "/v1beta/fileSearchStores/{}/documents/{}"): (
        "v1beta.fileSearchStores.documents",
        "get",
        "/v1beta/{name=fileSearchStores/*/documents/*}",
    ),
    ("GET", "/v1beta/fileSearchStores/{}/documents"): (
        "v1beta.fileSearchStores.documents",
        "list",
        "/v1beta/{parent=fileSearchStores/*}/documents",
    ),
    ("GET", "/v1beta/fileSearchStores/{}/operations/{}"): (
        "v1beta.fileSearchStores.operations",
        "get",
        "/v1beta/{name=fileSearchStores/*/operations/*}",
    ),
    ("GET", "/v1beta/fileSearchStores/{}/upload/operations/{}"): (
        "v1beta.fileSearchStores.upload.operations",
        "get",
        "/v1beta/{name=fileSearchStores/*/upload/operations/*}",
    ),
    ("DELETE", "/v1beta/files/{}"): (
        "v1beta.files",
        "delete",
        "/v1beta/{name=files/*}",
    ),
    ("GET", "/v1beta/files/{}"): (
        "v1beta.files",
        "get",
        "/v1beta/{name=files/*}",
    ),
    ("GET", "/v1beta/files"): (
        "v1beta.files",
        "list",
        "/v1beta/files",
    ),
    ("POST", "/v1beta/files:register"): (
        "v1beta.files",
        "register",
        "/v1beta/files:register",
    ),
    ("GET", "/v1beta/environments/{}/files"): (
        "v1beta.files",
        "download",
        "/v1beta/{parent=environments/*}/files",
    ),
    ("POST", "/v1beta/files"): (
        "v1beta.files",
        "upload",
        "/v1beta/files",
    ),
    ("POST", "/v1beta/fileSearchStores/{}:uploadToFileSearchStore"): (
        "v1beta.files",
        "uploadToFileSearchStore",
        "/v1beta/{fileSearchStoreName=fileSearchStores/*}:uploadToFileSearchStore",
    ),
    ("POST", "/v1beta/models/{}:asyncBatchEmbedContent"): (
        "v1beta.models",
        "asyncBatchEmbedContent",
        "/v1beta/{batch.model=models/*}:asyncBatchEmbedContent",
    ),
    ("POST", "/v1beta/models/{}:batchEmbedContents"): (
        "v1beta.models",
        "batchEmbedContents",
        "/v1beta/{model=models/*}:batchEmbedContents",
    ),
    ("POST", "/v1beta/models/{}:batchGenerateContent"): (
        "v1beta.models",
        "batchGenerateContent",
        "/v1beta/{batch.model=models/*}:batchGenerateContent",
    ),
    ("POST", "/v1beta/models/{}:countTokens"): (
        "v1beta.models",
        "countTokens",
        "/v1beta/{model=models/*}:countTokens",
    ),
    ("POST", "/v1beta/models/{}:embedContent"): (
        "v1beta.models",
        "embedContent",
        "/v1beta/{model=models/*}:embedContent",
    ),
    ("POST", "/v1beta/models/{}:generateContent"): (
        "v1beta.models",
        "generateContent",
        "/v1beta/{model=models/*}:generateContent",
    ),
    ("GET", "/v1beta/models/{}"): (
        "v1beta.models",
        "get",
        "/v1beta/{name=models/*}",
    ),
    ("GET", "/v1beta/models"): (
        "v1beta.models",
        "list",
        "/v1beta/models",
    ),
    ("POST", "/v1beta/models/{}:predict"): (
        "v1beta.models",
        "predict",
        "/v1beta/{model=models/*}:predict",
    ),
    ("POST", "/v1beta/models/{}:predictLongRunning"): (
        "v1beta.models",
        "predictLongRunning",
        "/v1beta/{model=models/*}:predictLongRunning",
    ),
    ("POST", "/v1beta/models/{}:streamGenerateContent"): (
        "v1beta.models",
        "streamGenerateContent",
        "/v1beta/{model=models/*}:streamGenerateContent",
    ),
    ("POST", "/v1beta/credentials"): (
        "v1beta.interactions",
        "CreateCredential",
        "/v1beta/credentials",
    ),
    ("POST", "/v1beta/interactions"): (
        "v1beta.interactions",
        "CreateInteraction",
        "/v1beta/interactions",
    ),
    ("POST", "/v1beta/interactions/{}/cancel"): (
        "v1beta.interactions",
        "cancelInteractionById",
        "/v1beta/interactions/{id}/cancel",
    ),
    ("GET", "/v1beta/credentials"): (
        "v1beta.interactions",
        "ListCredentials",
        "/v1beta/credentials",
    ),
    ("GET", "/v1beta/credentials/{}"): (
        "v1beta.interactions",
        "GetCredential",
        "/v1beta/credentials/{id}",
    ),
    ("GET", "/v1beta/interactions/{}"): (
        "v1beta.interactions",
        "getInteractionById",
        "/v1beta/interactions/{id}",
    ),
    ("PATCH", "/v1beta/credentials/{}"): (
        "v1beta.interactions",
        "UpdateCredential",
        "/v1beta/credentials/{id}",
    ),
    ("DELETE", "/v1beta/credentials/{}"): (
        "v1beta.interactions",
        "DeleteCredential",
        "/v1beta/credentials/{id}",
    ),
    ("DELETE", "/v1beta/interactions/{}"): (
        "v1beta.interactions",
        "deleteInteraction",
        "/v1beta/interactions/{id}",
    ),
    ("POST", "/v1beta/agents"): (
        "v1beta.agents",
        "CreateAgent",
        "/v1beta/agents",
    ),
    ("GET", "/v1beta/agents"): (
        "v1beta.agents",
        "ListAgents",
        "/v1beta/agents",
    ),
    ("GET", "/v1beta/agents/{}"): (
        "v1beta.agents",
        "GetAgent",
        "/v1beta/agents/{id}",
    ),
    ("DELETE", "/v1beta/agents/{}"): (
        "v1beta.agents",
        "DeleteAgent",
        "/v1beta/agents/{id}",
    ),
    # Agent update and agent templates, added in December 2026. The page lists
    # them as `{agentsId}` / `{templatesId}`; map them to `{id}` so PATCH shares
    # the `/v1beta/agents/{id}` path item with GET and DELETE.
    ("PATCH", "/v1beta/agents/{}"): (
        "v1beta.agents",
        "UpdateAgent",
        "/v1beta/agents/{id}",
    ),
    ("POST", "/v1beta/agents/templates"): (
        "v1beta.agents",
        "CreateAgentTemplate",
        "/v1beta/agents/templates",
    ),
    ("GET", "/v1beta/agents/templates"): (
        "v1beta.agents",
        "ListAgentTemplates",
        "/v1beta/agents/templates",
    ),
    ("GET", "/v1beta/agents/templates/{}"): (
        "v1beta.agents",
        "GetAgentTemplate",
        "/v1beta/agents/templates/{id}",
    ),
    ("PATCH", "/v1beta/agents/templates/{}"): (
        "v1beta.agents",
        "UpdateAgentTemplate",
        "/v1beta/agents/templates/{id}",
    ),
    ("DELETE", "/v1beta/agents/templates/{}"): (
        "v1beta.agents",
        "DeleteAgentTemplate",
        "/v1beta/agents/templates/{id}",
    ),
    ("POST", "/v1beta/webhooks"): (
        "v1beta.webhooks",
        "CreateWebhook",
        "/v1beta/webhooks",
    ),
    ("POST", "/v1beta/webhooks/{}:ping"): (
        "v1beta.webhooks",
        "PingWebhook",
        "/v1beta/webhooks/{id}:ping",
    ),
    ("POST", "/v1beta/webhooks/{}:rotateSigningSecret"): (
        "v1beta.webhooks",
        "RotateSigningSecret",
        "/v1beta/webhooks/{id}:rotateSigningSecret",
    ),
    ("GET", "/v1beta/webhooks"): (
        "v1beta.webhooks",
        "ListWebhooks",
        "/v1beta/webhooks",
    ),
    ("GET", "/v1beta/webhooks/{}"): (
        "v1beta.webhooks",
        "GetWebhook",
        "/v1beta/webhooks/{id}",
    ),
    ("PATCH", "/v1beta/webhooks/{}"): (
        "v1beta.webhooks",
        "UpdateWebhook",
        "/v1beta/webhooks/{id}",
    ),
    ("DELETE", "/v1beta/webhooks/{}"): (
        "v1beta.webhooks",
        "DeleteWebhook",
        "/v1beta/webhooks/{id}",
    ),
    ("POST", "/v1beta/triggers"): (
        "v1beta.triggers",
        "CreateTrigger",
        "/v1beta/triggers",
    ),
    ("POST", "/v1beta/triggers/{}/executions"): (
        "v1beta.triggers",
        "RunTrigger",
        "/v1beta/triggers/{trigger_id}/executions",
    ),
    ("GET", "/v1beta/triggers"): (
        "v1beta.triggers",
        "ListTriggers",
        "/v1beta/triggers",
    ),
    ("GET", "/v1beta/triggers/{}"): (
        "v1beta.triggers",
        "GetTrigger",
        "/v1beta/triggers/{id}",
    ),
    ("GET", "/v1beta/triggers/{}/executions"): (
        "v1beta.triggers",
        "ListTriggerExecutions",
        "/v1beta/triggers/{trigger_id}/executions",
    ),
    ("PATCH", "/v1beta/triggers/{}"): (
        "v1beta.triggers",
        "UpdateTrigger",
        "/v1beta/triggers/{id}",
    ),
    ("DELETE", "/v1beta/triggers/{}"): (
        "v1beta.triggers",
        "DeleteTrigger",
        "/v1beta/triggers/{id}",
    ),
    ("POST", "/v1beta/environments"): (
        "v1beta.environments",
        "CreateEnvironment",
        "/v1beta/environments",
    ),
    ("GET", "/v1beta/environments"): (
        "v1beta.environments",
        "ListEnvironments",
        "/v1beta/environments",
    ),
    ("GET", "/v1beta/environments/{}/files/{}"): (
        "v1beta.environments",
        "GetEnvironmentFiles",
        "/v1beta/environments/{environment}/files/{path}",
    ),
    ("GET", "/v1beta/environments/{}"): (
        "v1beta.environments",
        "GetEnvironment",
        "/v1beta/environments/{id}",
    ),
    ("DELETE", "/v1beta/environments/{}"): (
        "v1beta.environments",
        "DeleteEnvironment",
        "/v1beta/environments/{id}",
    ),
}
