> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# All methods

Every REST method in the Gemini API, grouped by reference page.
All paths below are relative to `https://generativelanguage.googleapis.com`.

## Gemini Interactions API  {% id="interactions-api" %}

See the [Gemini Interactions API reference](/api-reference/interactions-api) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Creating an interaction](/api-reference/interactions-api/create-interaction)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/interactions`

    Creates a new interaction.


  ---

  * [Canceling an interaction](/api-reference/interactions-api/cancel-interaction-by-id)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/interactions/{id}/cancel`

    Cancels an interaction by id.


  ---

  * [Getting an interaction](/api-reference/interactions-api/get-interaction-by-id)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/interactions/{id}`

    Retrieves the full details of a single interaction based on its `Interaction.id`.


  ---

  * [Deleting an interaction](/api-reference/interactions-api/delete-interaction)
  *     {% mark class="http-delete" %}{% icon name="close" /%}`DELETE`{% /mark %} `/v1beta/interactions/{id}`

    Deletes the interaction by id.

{% /table %}

## Gemini Agents API  {% id="agents" %}

See the [Gemini Agents API reference](/api-reference/agents) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Creating an agent](/api-reference/agents/create-agent)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/agents`

    Creates a new Agent (Typed version for SDK).


  ---

  * [Listing agents](/api-reference/agents/list-agents)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/agents`

    Lists all Agents.


  ---

  * [Getting an agent](/api-reference/agents/get-agent)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/agents/{agentsId}`

    Gets a specific Agent.


  ---

  * [Deleting an agent](/api-reference/agents/delete-agent)
  *     {% mark class="http-delete" %}{% icon name="close" /%}`DELETE`{% /mark %} `/v1beta/agents/{agentsId}`

    Deletes an Agent.

{% /table %}

## Gemini Webhooks API  {% id="webhooks" %}

See the [Gemini Webhooks API reference](/api-reference/webhooks) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Creating a webhook](/api-reference/webhooks/create-webhook)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/webhooks`

    Creates a new Webhook.


  ---

  * [Pinging a webhook](/api-reference/webhooks/ping-webhook)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/webhooks/{id}:ping`

    Sends a ping event to a Webhook.


  ---

  * [Rotating a webhook signing secret](/api-reference/webhooks/rotate-signing-secret)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/webhooks/{id}:rotateSigningSecret`

    Generates a new signing secret for a Webhook.


  ---

  * [Listing webhooks](/api-reference/webhooks/list-webhooks)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/webhooks`

    Lists all Webhooks.


  ---

  * [Getting a webhook](/api-reference/webhooks/get-webhook)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/webhooks/{id}`

    Gets a specific Webhook.


  ---

  * [Updating a webhook](/api-reference/webhooks/update-webhook)
  *     {% mark class="http-patch" %}{% icon name="north_east" /%}`PATCH`{% /mark %} `/v1beta/webhooks/{id}`

    Updates an existing Webhook.


  ---

  * [Deleting a webhook](/api-reference/webhooks/delete-webhook)
  *     {% mark class="http-delete" %}{% icon name="close" /%}`DELETE`{% /mark %} `/v1beta/webhooks/{id}`

    Deletes a Webhook.

{% /table %}

## Gemini Triggers API  {% id="triggers" %}

See the [Gemini Triggers API reference](/api-reference/triggers) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Creating a trigger](/api-reference/triggers/create-trigger)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/triggers`

    Creates a new trigger that will invoke the specified agent on the given cron schedule.


  ---

  * [Running a trigger](/api-reference/triggers/run-trigger)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/triggers/{triggerId}/executions`

    Runs a trigger immediately.


  ---

  * [Listing triggers](/api-reference/triggers/list-triggers)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/triggers`

    Lists triggers for a project.


  ---

  * [Getting a trigger](/api-reference/triggers/get-trigger)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/triggers/{id}`

    Gets details of a single trigger.


  ---

  * [Listing trigger executions](/api-reference/triggers/list-trigger-executions)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/triggers/{triggerId}/executions`

    Lists executions for a trigger.


  ---

  * [Updating a trigger](/api-reference/triggers/update-trigger)
  *     {% mark class="http-patch" %}{% icon name="north_east" /%}`PATCH`{% /mark %} `/v1beta/triggers/{id}`

    Updates a trigger.


  ---

  * [Deleting a trigger](/api-reference/triggers/delete-trigger)
  *     {% mark class="http-delete" %}{% icon name="close" /%}`DELETE`{% /mark %} `/v1beta/triggers/{id}`

    Deletes a trigger.

{% /table %}

## Gemini Environments API  {% id="environments" %}

See the [Gemini Environments API reference](/api-reference/environments) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Creating an environment](/api-reference/environments/create-environment)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/environments`

    Creates an environment.


  ---

  * [Listing environments](/api-reference/environments/list-environments)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/environments`

    Lists environments.


  ---

  * [Getting environment files](/api-reference/environments/get-environment-files)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/environments/{environment}/files/{path}`

    Retrieves file metadata or directory contents from an environment's snapshot.


  ---

  * [Getting an environment](/api-reference/environments/get-environment)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/environments/{id}`

    Gets an environment.


  ---

  * [Uploading an environment file](/api-reference/environments/start-environment-file-upload)
  *     {% mark class="http-put" %}{% icon name="north_east" /%}`PUT`{% /mark %} `/upload/v1beta/environments/{environment}/files/{path}`

    Starts a resumable upload session for a file in an environment workspace.


  ---

  * [Deleting an environment](/api-reference/environments/delete-environment)
  *     {% mark class="http-delete" %}{% icon name="close" /%}`DELETE`{% /mark %} `/v1beta/environments/{id}`

    Deletes an environment.

{% /table %}

## Gemini Voices API  {% id="voices" %}

See the [Gemini Voices API reference](/api-reference/voices) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Creating a voice](/api-reference/voices/create-voice)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/voices`

    Creates a custom voice from a natural-language prompt (`VOICE_TYPE_PROMPTED`) or from reference and consent audio recordings (`VOICE_TYPE_REPLICATED`).


  ---

  * [Listing voices](/api-reference/voices/list-voices)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/voices`

    Lists custom stored voices owned by the caller (ordered newest first) followed by prebuilt system voices from Google's voice catalog.


  ---

  * [Getting a voice](/api-reference/voices/get-voice)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/voices/{voicesId}`

    Gets a custom stored voice (`store = true`) by resource name.


  ---

  * [Deleting a voice](/api-reference/voices/delete-voice)
  *     {% mark class="http-delete" %}{% icon name="close" /%}`DELETE`{% /mark %} `/v1beta/voices/{voicesId}`

    Deletes a custom stored voice (`store = true`) by resource name.

{% /table %}

## Gemini Credentials API  {% id="credentials" %}

See the [Gemini Credentials API reference](/api-reference/credentials) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Creating a credential](/api-reference/credentials/create-credential)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/credentials`

    Creates a new credential.


  ---

  * [Listing credentials](/api-reference/credentials/list-credentials)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/credentials`

    Lists credentials.


  ---

  * [Getting a credential](/api-reference/credentials/get-credential)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/credentials/{id}`

    Gets a credential by ID.


  ---

  * [Updating a credential](/api-reference/credentials/update-credential)
  *     {% mark class="http-patch" %}{% icon name="north_east" /%}`PATCH`{% /mark %} `/v1beta/credentials/{id}`

    Updates a credential.


  ---

  * [Deleting a credential](/api-reference/credentials/delete-credential)
  *     {% mark class="http-delete" %}{% icon name="close" /%}`DELETE`{% /mark %} `/v1beta/credentials/{id}`

    Deletes a credential.

{% /table %}

## Gemini Decisions API  {% id="decisions" %}

See the [Gemini Decisions API reference](/api-reference/decisions) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Creating a decision](/api-reference/decisions/create-decision)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/decisions`

    Evaluates a batch of structured decision questions against a shared input.

{% /table %}

## Generating content  {% id="generate-content" %}

See the [Generating content reference](/api-reference/generate-content) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Generating content](/api-reference/generate-content/generate-content)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/models/{model}:generateContent`

    Generates a model response given an input `GenerateContentRequest`.


  ---

  * [Streaming generated content](/api-reference/generate-content/stream-generate-content)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/models/{model}:streamGenerateContent`

    Generates a [streamed response](/docs/text-generation#streaming-responses) from the model given an input `GenerateContentRequest`.


  ---

  * [Creating an ephemeral auth token](/api-reference/generate-content/create-token)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/auth_tokens`

    Creates a token that can be used to constrain the behavior of a BidiGenerateContent session.

{% /table %}

## Models  {% id="models" %}

See the [Models reference](/api-reference/models) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Getting a model](/api-reference/models/get-model)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/models/{model}`

    Gets information about a specific `Model` such as its version number, token limits, [parameters](/docs/prompting-strategies#model-parameters) and other metadata.


  ---

  * [Listing models](/api-reference/models/list-models)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/models`

    Lists the [`Model`s](/docs/models) available through the Gemini API.

{% /table %}

## Batch API  {% id="batch-api" %}

See the [Batch API reference](/api-reference/batch-api) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Creating a content generation batch](/api-reference/batch-api/batch-generate-content)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/models/{model}:batchGenerateContent`

    Enqueues a batch of `GenerateContent` requests for batch processing.


  ---

  * [Creating an embedding batch](/api-reference/batch-api/async-batch-embed-content)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/models/{model}:asyncBatchEmbedContent`

    Enqueues a batch of `EmbedContent` requests for batch processing.


  ---

  * [Getting a batch](/api-reference/batch-api/get-batch)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/batches/{generateContentBatch}`

    Gets the latest state of a long-running operation.


  ---

  * [Listing batches](/api-reference/batch-api/list-batches)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/batches`

    Lists operations that match the specified filter in the request.


  ---

  * [Cancelling a batch](/api-reference/batch-api/cancel-batch)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/batches/{generateContentBatch}:cancel`

    Starts asynchronous cancellation on a long-running operation.


  ---

  * [Deleting a batch](/api-reference/batch-api/delete-batch)
  *     {% mark class="http-delete" %}{% icon name="close" /%}`DELETE`{% /mark %} `/v1beta/batches/{generateContentBatch}`

    Deletes a long-running operation.


  ---

  * [Updating a content generation batch](/api-reference/batch-api/update-generate-content-batch)
  *     {% mark class="http-patch" %}{% icon name="north_east" /%}`PATCH`{% /mark %} `/v1beta/batches/{generateContentBatch}:updateGenerateContentBatch`

    Updates a batch of GenerateContent requests for batch processing.


  ---

  * [Updating an embedding batch](/api-reference/batch-api/update-embed-content-batch)
  *     {% mark class="http-patch" %}{% icon name="north_east" /%}`PATCH`{% /mark %} `/v1beta/batches/{generateContentBatch}:updateEmbedContentBatch`

    Updates a batch of EmbedContent requests for batch processing.

{% /table %}

## Using files  {% id="files" %}

See the [Using files reference](/api-reference/files) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Getting a file](/api-reference/files/get-file)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/files/{file}`

    Gets the metadata for the given `File`.


  ---

  * [Listing files](/api-reference/files/list-files)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/files`

    Lists the metadata for `File`s owned by the requesting project.


  ---

  * [Deleting a file](/api-reference/files/delete-file)
  *     {% mark class="http-delete" %}{% icon name="close" /%}`DELETE`{% /mark %} `/v1beta/files/{file}`

    Deletes the `File`.


  ---

  * [Registering files](/api-reference/files/register-files)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/files:register`

    Registers a Google Cloud Storage files with FileService.


  ---

  * [Creating a file](/api-reference/files/create-file)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/files`

    Creates a `File`.

{% /table %}

## Counting tokens  {% id="tokens" %}

See the [Counting tokens reference](/api-reference/tokens) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Counting tokens](/api-reference/tokens/count-tokens)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/models/{model}:countTokens`

    Runs a model's tokenizer on input `Content` and returns the token count.

{% /table %}

## Caching  {% id="caching" %}

See the [Caching reference](/api-reference/caching) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Creating cached content](/api-reference/caching/create-cached-content)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/cachedContents`

    Creates CachedContent resource.


  ---

  * [Listing cached content](/api-reference/caching/list-cached-contents)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/cachedContents`

    Lists CachedContents.


  ---

  * [Getting cached content](/api-reference/caching/get-cached-content)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/cachedContents/{id}`

    Reads CachedContent resource.


  ---

  * [Updating cached content](/api-reference/caching/update-cached-content)
  *     {% mark class="http-patch" %}{% icon name="north_east" /%}`PATCH`{% /mark %} `/v1beta/cachedContents/{id}`

    Updates CachedContent resource (only expiration is updatable).


  ---

  * [Deleting cached content](/api-reference/caching/delete-cached-content)
  *     {% mark class="http-delete" %}{% icon name="close" /%}`DELETE`{% /mark %} `/v1beta/cachedContents/{id}`

    Deletes CachedContent resource.

{% /table %}

## Embeddings  {% id="embeddings" %}

See the [Embeddings reference](/api-reference/embeddings) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Embedding content](/api-reference/embeddings/embed-content)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/models/{model}:embedContent`

    Generates a text embedding vector from the input `Content` using the specified [Gemini Embedding model](/docs/models#specialized-task-models).


  ---

  * [Embedding a batch of contents](/api-reference/embeddings/batch-embed-contents)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/models/{model}:batchEmbedContents`

    Generates multiple embedding vectors from the input `Content` which consists of a batch of strings represented as `EmbedContentRequest` objects.


  ---

  * [Creating an embedding batch](/api-reference/embeddings/async-batch-embed-content)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/models/{model}:asyncBatchEmbedContent`

    Enqueues a batch of `EmbedContent` requests for batch processing.

{% /table %}

## File Search Stores  {% id="file-search-file-search-stores" %}

See the [File Search Stores reference](/api-reference/file-search/file-search-stores) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Creating a file search store](/api-reference/file-search/file-search-stores/create-file-search-store)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/fileSearchStores`

    Creates an empty `FileSearchStore`.


  ---

  * [Deleting a file search store](/api-reference/file-search/file-search-stores/delete-file-search-store)
  *     {% mark class="http-delete" %}{% icon name="close" /%}`DELETE`{% /mark %} `/v1beta/fileSearchStores/{fileSearchStore}`

    Deletes a `FileSearchStore`.


  ---

  * [Getting a file search store](/api-reference/file-search/file-search-stores/get-file-search-store)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/fileSearchStores/{fileSearchStore}`

    Gets information about a specific `FileSearchStore`.


  ---

  * [Listing file search stores](/api-reference/file-search/file-search-stores/list-file-search-stores)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/fileSearchStores`

    Lists all `FileSearchStores` owned by the user.


  ---

  * [Importing a file](/api-reference/file-search/file-search-stores/import-file)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/fileSearchStores/{fileSearchStore}:importFile`

    Imports a `File` from File Service to a `FileSearchStore`.


  ---

  * [Getting an operation](/api-reference/file-search/file-search-stores/get-file-search-store-operation)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/fileSearchStores/{fileSearchStore}/operations/{operation}`

    Gets the latest state of a long-running operation.


  ---

  * [Getting an upload operation](/api-reference/file-search/file-search-stores/get-file-search-store-upload-operation)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/fileSearchStores/{fileSearchStoresId}/upload/operations/{operationsId}`

    Gets the latest state of a long-running operation.


  ---

  * [Uploading to a file search store](/api-reference/file-search/file-search-stores/upload-to-file-search-store)
  *     {% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `/v1beta/fileSearchStores/{fileSearchStore}:uploadToFileSearchStore`

    Uploads data to a FileSearchStore, preprocesses and chunks before storing it in a FileSearchStore Document.

{% /table %}

## Documents  {% id="file-search-documents" %}

See the [Documents reference](/api-reference/file-search/documents) for request and response details.

{% table %}
  * Method
  * HTTP request

  ---

  * [Deleting a document](/api-reference/file-search/documents/delete-document)
  *     {% mark class="http-delete" %}{% icon name="close" /%}`DELETE`{% /mark %} `/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}`

    Deletes a `Document`.


  ---

  * [Getting a document](/api-reference/file-search/documents/get-document)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}`

    Gets information about a specific `Document`.


  ---

  * [Listing documents](/api-reference/file-search/documents/list-documents)
  *     {% mark class="http-get" %}{% icon name="south_west" /%}`GET`{% /mark %} `/v1beta/fileSearchStores/{fileSearchStore}/documents`

    Lists all `Document`s in a `Corpus`.

{% /table %}

