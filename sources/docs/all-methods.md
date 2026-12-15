> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# All methods

Every REST method in the Gemini API, grouped by reference page.
All paths below are relative to `https://generativelanguage.googleapis.com`.

## Gemini Interactions API {#interactions-api}

See the [Gemini Interactions API reference](/api-reference/interactions-api) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating an interaction](/api-reference/interactions-api/create-interaction)

</th>
<th>

`POST` `/v1beta/interactions`

Creates a new interaction.

</th>
</tr>
<tr>
<td>

[Canceling an interaction](/api-reference/interactions-api/cancel-interaction-by-id)

</td>
<td>

`POST` `/v1beta/interactions/{id}/cancel`

Cancels an interaction by id.

</td>
</tr>
<tr>
<td>

[Getting an interaction](/api-reference/interactions-api/get-interaction-by-id)

</td>
<td>

`GET` `/v1beta/interactions/{id}`

Retrieves the full details of a single interaction based on its `Interaction.id`.

</td>
</tr>
<tr>
<td>

[Deleting an interaction](/api-reference/interactions-api/delete-interaction)

</td>
<td>

`DELETE` `/v1beta/interactions/{id}`

Deletes the interaction by id.

</td>
</tr>
</tbody>
</table>

## Gemini Agents API {#agents}

See the [Gemini Agents API reference](/api-reference/agents) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating an agent](/api-reference/agents/create-agent)

</th>
<th>

`POST` `/v1beta/agents`

Creates a new Agent (Typed version for SDK).

</th>
</tr>
<tr>
<td>

[Creating an agent template](/api-reference/agents/create-agent-template)

</td>
<td>

`POST` `/v1beta/agents/templates`

Creates a new AgentTemplate.

</td>
</tr>
<tr>
<td>

[Listing agents](/api-reference/agents/list-agents)

</td>
<td>

`GET` `/v1beta/agents`

Lists all Agents.

</td>
</tr>
<tr>
<td>

[Listing agent templates](/api-reference/agents/list-agent-templates)

</td>
<td>

`GET` `/v1beta/agents/templates`

Lists all AgentTemplates.

</td>
</tr>
<tr>
<td>

[Getting an agent template](/api-reference/agents/get-agent-template)

</td>
<td>

`GET` `/v1beta/agents/templates/{templatesId}`

Gets a specific AgentTemplate.

</td>
</tr>
<tr>
<td>

[Getting an agent](/api-reference/agents/get-agent)

</td>
<td>

`GET` `/v1beta/agents/{agentsId}`

Gets a specific Agent.

</td>
</tr>
<tr>
<td>

[Updating an agent template](/api-reference/agents/update-agent-template)

</td>
<td>

`PATCH` `/v1beta/agents/templates/{templatesId}`

Updates an existing AgentTemplate by creating a new immutable version.

</td>
</tr>
<tr>
<td>

[Updating an agent](/api-reference/agents/update-agent)

</td>
<td>

`PATCH` `/v1beta/agents/{agentsId}`

Updates an existing Agent.

</td>
</tr>
<tr>
<td>

[Deleting an agent template](/api-reference/agents/delete-agent-template)

</td>
<td>

`DELETE` `/v1beta/agents/templates/{templatesId}`

Deletes an AgentTemplate and all its versions.

</td>
</tr>
<tr>
<td>

[Deleting an agent](/api-reference/agents/delete-agent)

</td>
<td>

`DELETE` `/v1beta/agents/{agentsId}`

Deletes an Agent.

</td>
</tr>
</tbody>
</table>

## Gemini Webhooks API {#webhooks}

See the [Gemini Webhooks API reference](/api-reference/webhooks) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating a webhook](/api-reference/webhooks/create-webhook)

</th>
<th>

`POST` `/v1beta/webhooks`

Creates a new Webhook.

</th>
</tr>
<tr>
<td>

[Pinging a webhook](/api-reference/webhooks/ping-webhook)

</td>
<td>

`POST` `/v1beta/webhooks/{id}:ping`

Sends a ping event to a Webhook.

</td>
</tr>
<tr>
<td>

[Rotating a webhook signing secret](/api-reference/webhooks/rotate-signing-secret)

</td>
<td>

`POST` `/v1beta/webhooks/{id}:rotateSigningSecret`

Generates a new signing secret for a Webhook.

</td>
</tr>
<tr>
<td>

[Listing webhooks](/api-reference/webhooks/list-webhooks)

</td>
<td>

`GET` `/v1beta/webhooks`

Lists all Webhooks.

</td>
</tr>
<tr>
<td>

[Getting a webhook](/api-reference/webhooks/get-webhook)

</td>
<td>

`GET` `/v1beta/webhooks/{id}`

Gets a specific Webhook.

</td>
</tr>
<tr>
<td>

[Updating a webhook](/api-reference/webhooks/update-webhook)

</td>
<td>

`PATCH` `/v1beta/webhooks/{id}`

Updates an existing Webhook.

</td>
</tr>
<tr>
<td>

[Deleting a webhook](/api-reference/webhooks/delete-webhook)

</td>
<td>

`DELETE` `/v1beta/webhooks/{id}`

Deletes a Webhook.

</td>
</tr>
</tbody>
</table>

## Gemini Triggers API {#triggers}

See the [Gemini Triggers API reference](/api-reference/triggers) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating a trigger](/api-reference/triggers/create-trigger)

</th>
<th>

`POST` `/v1beta/triggers`

Creates a new trigger that will invoke the specified agent on the given cron schedule.

</th>
</tr>
<tr>
<td>

[Running a trigger](/api-reference/triggers/run-trigger)

</td>
<td>

`POST` `/v1beta/triggers/{triggerId}/executions`

Runs a trigger immediately.

</td>
</tr>
<tr>
<td>

[Listing triggers](/api-reference/triggers/list-triggers)

</td>
<td>

`GET` `/v1beta/triggers`

Lists triggers for a project.

</td>
</tr>
<tr>
<td>

[Getting a trigger](/api-reference/triggers/get-trigger)

</td>
<td>

`GET` `/v1beta/triggers/{id}`

Gets details of a single trigger.

</td>
</tr>
<tr>
<td>

[Listing trigger executions](/api-reference/triggers/list-trigger-executions)

</td>
<td>

`GET` `/v1beta/triggers/{triggerId}/executions`

Lists executions for a trigger.

</td>
</tr>
<tr>
<td>

[Updating a trigger](/api-reference/triggers/update-trigger)

</td>
<td>

`PATCH` `/v1beta/triggers/{id}`

Updates a trigger.

</td>
</tr>
<tr>
<td>

[Deleting a trigger](/api-reference/triggers/delete-trigger)

</td>
<td>

`DELETE` `/v1beta/triggers/{id}`

Deletes a trigger.

</td>
</tr>
</tbody>
</table>

## Gemini Environments API {#environments}

See the [Gemini Environments API reference](/api-reference/environments) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating an environment](/api-reference/environments/create-environment)

</th>
<th>

`POST` `/v1beta/environments`

Creates an environment.

</th>
</tr>
<tr>
<td>

[Listing environments](/api-reference/environments/list-environments)

</td>
<td>

`GET` `/v1beta/environments`

Lists environments.

</td>
</tr>
<tr>
<td>

[Getting environment files](/api-reference/environments/get-environment-files)

</td>
<td>

`GET` `/v1beta/environments/{environment}/files/{path}`

Retrieves file metadata or directory contents from an environment's snapshot.

</td>
</tr>
<tr>
<td>

[Getting an environment](/api-reference/environments/get-environment)

</td>
<td>

`GET` `/v1beta/environments/{id}`

Gets an environment.

</td>
</tr>
<tr>
<td>

[Uploading an environment file](/api-reference/environments/start-environment-file-upload)

</td>
<td>

`PUT` `/upload/v1beta/environments/{environment}/files/{path}`

Starts a resumable upload session for a file in an environment workspace.

</td>
</tr>
<tr>
<td>

[Deleting an environment](/api-reference/environments/delete-environment)

</td>
<td>

`DELETE` `/v1beta/environments/{id}`

Deletes an environment.

</td>
</tr>
</tbody>
</table>

## Gemini Voices API {#voices}

See the [Gemini Voices API reference](/api-reference/voices) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating a voice](/api-reference/voices/create-voice)

</th>
<th>

`POST` `/v1beta/voices`

Creates a custom voice from a natural-language prompt (`VOICE_TYPE_PROMPTED`) or from reference and consent audio recordings (`VOICE_TYPE_REPLICATED`).

</th>
</tr>
<tr>
<td>

[Listing voices](/api-reference/voices/list-voices)

</td>
<td>

`GET` `/v1beta/voices`

Lists custom stored voices owned by the caller (ordered newest first) followed by prebuilt system voices from Google's voice catalog.

</td>
</tr>
<tr>
<td>

[Getting a voice](/api-reference/voices/get-voice)

</td>
<td>

`GET` `/v1beta/voices/{voicesId}`

Gets a custom stored voice (`store = true`) by resource name.

</td>
</tr>
<tr>
<td>

[Deleting a voice](/api-reference/voices/delete-voice)

</td>
<td>

`DELETE` `/v1beta/voices/{voicesId}`

Deletes a custom stored voice (`store = true`) by resource name.

</td>
</tr>
</tbody>
</table>

## Gemini Credentials API {#credentials}

See the [Gemini Credentials API reference](/api-reference/credentials) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating a credential](/api-reference/credentials/create-credential)

</th>
<th>

`POST` `/v1beta/credentials`

Creates a new credential.

</th>
</tr>
<tr>
<td>

[Listing credentials](/api-reference/credentials/list-credentials)

</td>
<td>

`GET` `/v1beta/credentials`

Lists credentials.

</td>
</tr>
<tr>
<td>

[Getting a credential](/api-reference/credentials/get-credential)

</td>
<td>

`GET` `/v1beta/credentials/{id}`

Gets a credential by ID.

</td>
</tr>
<tr>
<td>

[Updating a credential](/api-reference/credentials/update-credential)

</td>
<td>

`PATCH` `/v1beta/credentials/{id}`

Updates a credential.

</td>
</tr>
<tr>
<td>

[Deleting a credential](/api-reference/credentials/delete-credential)

</td>
<td>

`DELETE` `/v1beta/credentials/{id}`

Deletes a credential.

</td>
</tr>
</tbody>
</table>

## Gemini Decisions API {#decisions}

See the [Gemini Decisions API reference](/api-reference/decisions) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating a decision](/api-reference/decisions/create-decision)

</th>
<th>

`POST` `/v1beta/decisions`

Evaluates a batch of structured decision questions against a shared input.

</th>
</tr>
</tbody>
</table>

## Generating content {#generate-content}

See the [Generating content reference](/api-reference/generate-content) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Generating content](/api-reference/generate-content/generate-content)

</th>
<th>

`POST` `/v1beta/models/{model}:generateContent`

Generates a model response given an input `GenerateContentRequest`.

</th>
</tr>
<tr>
<td>

[Streaming generated content](/api-reference/generate-content/stream-generate-content)

</td>
<td>

`POST` `/v1beta/models/{model}:streamGenerateContent`

Generates a [streamed response](/docs/text-generation#streaming-responses) from the model given an input `GenerateContentRequest`.

</td>
</tr>
<tr>
<td>

[Creating an ephemeral auth token](/api-reference/generate-content/create-token)

</td>
<td>

`POST` `/v1beta/auth_tokens`

Creates a token that can be used to constrain the behavior of a BidiGenerateContent session.

</td>
</tr>
</tbody>
</table>

## Models {#models}

See the [Models reference](/api-reference/models) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Getting a model](/api-reference/models/get-model)

</th>
<th>

`GET` `/v1beta/models/{model}`

Gets information about a specific `Model` such as its version number, token limits, [parameters](/docs/prompting-strategies#model-parameters) and other metadata.

</th>
</tr>
<tr>
<td>

[Listing models](/api-reference/models/list-models)

</td>
<td>

`GET` `/v1beta/models`

Lists the [`Model`s](/docs/models) available through the Gemini API.

</td>
</tr>
</tbody>
</table>

## Batch API {#batch-api}

See the [Batch API reference](/api-reference/batch-api) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating a content generation batch](/api-reference/batch-api/batch-generate-content)

</th>
<th>

`POST` `/v1beta/models/{model}:batchGenerateContent`

Enqueues a batch of `GenerateContent` requests for batch processing.

</th>
</tr>
<tr>
<td>

[Creating an embedding batch](/api-reference/batch-api/async-batch-embed-content)

</td>
<td>

`POST` `/v1beta/models/{model}:asyncBatchEmbedContent`

Enqueues a batch of `EmbedContent` requests for batch processing.

</td>
</tr>
<tr>
<td>

[Getting a batch](/api-reference/batch-api/get-batch)

</td>
<td>

`GET` `/v1beta/batches/{generateContentBatch}`

Gets the latest state of a long-running operation.

</td>
</tr>
<tr>
<td>

[Listing batches](/api-reference/batch-api/list-batches)

</td>
<td>

`GET` `/v1beta/batches`

Lists operations that match the specified filter in the request.

</td>
</tr>
<tr>
<td>

[Cancelling a batch](/api-reference/batch-api/cancel-batch)

</td>
<td>

`POST` `/v1beta/batches/{generateContentBatch}:cancel`

Starts asynchronous cancellation on a long-running operation.

</td>
</tr>
<tr>
<td>

[Deleting a batch](/api-reference/batch-api/delete-batch)

</td>
<td>

`DELETE` `/v1beta/batches/{generateContentBatch}`

Deletes a long-running operation.

</td>
</tr>
<tr>
<td>

[Updating a content generation batch](/api-reference/batch-api/update-generate-content-batch)

</td>
<td>

`PATCH` `/v1beta/batches/{generateContentBatch}:updateGenerateContentBatch`

Updates a batch of GenerateContent requests for batch processing.

</td>
</tr>
<tr>
<td>

[Updating an embedding batch](/api-reference/batch-api/update-embed-content-batch)

</td>
<td>

`PATCH` `/v1beta/batches/{generateContentBatch}:updateEmbedContentBatch`

Updates a batch of EmbedContent requests for batch processing.

</td>
</tr>
</tbody>
</table>

## Using files {#files}

See the [Using files reference](/api-reference/files) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Getting a file](/api-reference/files/get-file)

</th>
<th>

`GET` `/v1beta/files/{file}`

Gets the metadata for the given `File`.

</th>
</tr>
<tr>
<td>

[Listing files](/api-reference/files/list-files)

</td>
<td>

`GET` `/v1beta/files`

Lists the metadata for `File`s owned by the requesting project.

</td>
</tr>
<tr>
<td>

[Deleting a file](/api-reference/files/delete-file)

</td>
<td>

`DELETE` `/v1beta/files/{file}`

Deletes the `File`.

</td>
</tr>
<tr>
<td>

[Registering files](/api-reference/files/register-files)

</td>
<td>

`POST` `/v1beta/files:register`

Registers a Google Cloud Storage files with FileService.

</td>
</tr>
<tr>
<td>

[Creating a file](/api-reference/files/create-file)

</td>
<td>

`POST` `/v1beta/files`

Creates a `File`.

</td>
</tr>
</tbody>
</table>

## Counting tokens {#tokens}

See the [Counting tokens reference](/api-reference/tokens) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Counting tokens](/api-reference/tokens/count-tokens)

</th>
<th>

`POST` `/v1beta/models/{model}:countTokens`

Runs a model's tokenizer on input `Content` and returns the token count.

</th>
</tr>
</tbody>
</table>

## Caching {#caching}

See the [Caching reference](/api-reference/caching) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating cached content](/api-reference/caching/create-cached-content)

</th>
<th>

`POST` `/v1beta/cachedContents`

Creates CachedContent resource.

</th>
</tr>
<tr>
<td>

[Listing cached content](/api-reference/caching/list-cached-contents)

</td>
<td>

`GET` `/v1beta/cachedContents`

Lists CachedContents.

</td>
</tr>
<tr>
<td>

[Getting cached content](/api-reference/caching/get-cached-content)

</td>
<td>

`GET` `/v1beta/cachedContents/{id}`

Reads CachedContent resource.

</td>
</tr>
<tr>
<td>

[Updating cached content](/api-reference/caching/update-cached-content)

</td>
<td>

`PATCH` `/v1beta/cachedContents/{id}`

Updates CachedContent resource (only expiration is updatable).

</td>
</tr>
<tr>
<td>

[Deleting cached content](/api-reference/caching/delete-cached-content)

</td>
<td>

`DELETE` `/v1beta/cachedContents/{id}`

Deletes CachedContent resource.

</td>
</tr>
</tbody>
</table>

## Embeddings {#embeddings}

See the [Embeddings reference](/api-reference/embeddings) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Embedding content](/api-reference/embeddings/embed-content)

</th>
<th>

`POST` `/v1beta/models/{model}:embedContent`

Generates a text embedding vector from the input `Content` using the specified [Gemini Embedding model](/docs/models#specialized-task-models).

</th>
</tr>
<tr>
<td>

[Embedding a batch of contents](/api-reference/embeddings/batch-embed-contents)

</td>
<td>

`POST` `/v1beta/models/{model}:batchEmbedContents`

Generates multiple embedding vectors from the input `Content` which consists of a batch of strings represented as `EmbedContentRequest` objects.

</td>
</tr>
<tr>
<td>

[Creating an embedding batch](/api-reference/embeddings/async-batch-embed-content)

</td>
<td>

`POST` `/v1beta/models/{model}:asyncBatchEmbedContent`

Enqueues a batch of `EmbedContent` requests for batch processing.

</td>
</tr>
</tbody>
</table>

## File Search Stores {#file-search-file-search-stores}

See the [File Search Stores reference](/api-reference/file-search/file-search-stores) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating a file search store](/api-reference/file-search/file-search-stores/create-file-search-store)

</th>
<th>

`POST` `/v1beta/fileSearchStores`

Creates an empty `FileSearchStore`.

</th>
</tr>
<tr>
<td>

[Deleting a file search store](/api-reference/file-search/file-search-stores/delete-file-search-store)

</td>
<td>

`DELETE` `/v1beta/fileSearchStores/{fileSearchStore}`

Deletes a `FileSearchStore`.

</td>
</tr>
<tr>
<td>

[Getting a file search store](/api-reference/file-search/file-search-stores/get-file-search-store)

</td>
<td>

`GET` `/v1beta/fileSearchStores/{fileSearchStore}`

Gets information about a specific `FileSearchStore`.

</td>
</tr>
<tr>
<td>

[Listing file search stores](/api-reference/file-search/file-search-stores/list-file-search-stores)

</td>
<td>

`GET` `/v1beta/fileSearchStores`

Lists all `FileSearchStores` owned by the user.

</td>
</tr>
<tr>
<td>

[Importing a file](/api-reference/file-search/file-search-stores/import-file)

</td>
<td>

`POST` `/v1beta/fileSearchStores/{fileSearchStore}:importFile`

Imports a `File` from File Service to a `FileSearchStore`.

</td>
</tr>
<tr>
<td>

[Getting an operation](/api-reference/file-search/file-search-stores/get-file-search-store-operation)

</td>
<td>

`GET` `/v1beta/fileSearchStores/{fileSearchStore}/operations/{operation}`

Gets the latest state of a long-running operation.

</td>
</tr>
<tr>
<td>

[Getting an upload operation](/api-reference/file-search/file-search-stores/get-file-search-store-upload-operation)

</td>
<td>

`GET` `/v1beta/fileSearchStores/{fileSearchStoresId}/upload/operations/{operationsId}`

Gets the latest state of a long-running operation.

</td>
</tr>
<tr>
<td>

[Uploading to a file search store](/api-reference/file-search/file-search-stores/upload-to-file-search-store)

</td>
<td>

`POST` `/v1beta/fileSearchStores/{fileSearchStore}:uploadToFileSearchStore`

Uploads data to a FileSearchStore, preprocesses and chunks before storing it in a FileSearchStore Document.

</td>
</tr>
</tbody>
</table>

## Documents {#file-search-documents}

See the [Documents reference](/api-reference/file-search/documents) for request and response details.

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Deleting a document](/api-reference/file-search/documents/delete-document)

</th>
<th>

`DELETE` `/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}`

Deletes a `Document`.

</th>
</tr>
<tr>
<td>

[Getting a document](/api-reference/file-search/documents/get-document)

</td>
<td>

`GET` `/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}`

Gets information about a specific `Document`.

</td>
</tr>
<tr>
<td>

[Listing documents](/api-reference/file-search/documents/list-documents)

</td>
<td>

`GET` `/v1beta/fileSearchStores/{fileSearchStore}/documents`

Lists all `Document`s in a `Corpus`.

</td>
</tr>
</tbody>
</table>

