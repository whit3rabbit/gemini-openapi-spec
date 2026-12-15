> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# File Search Stores

The File Search API provides a hosted question answering service for building Retrieval Augmented Generation (RAG) systems using Google's infrastructure.

## Methods {#methods}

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

Creates an empty [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore).

</th>
</tr>
<tr>
<td>

[Deleting a file search store](/api-reference/file-search/file-search-stores/delete-file-search-store)

</td>
<td>

`DELETE` `/v1beta/fileSearchStores/{fileSearchStore}`

Deletes a [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore).

</td>
</tr>
<tr>
<td>

[Getting a file search store](/api-reference/file-search/file-search-stores/get-file-search-store)

</td>
<td>

`GET` `/v1beta/fileSearchStores/{fileSearchStore}`

Gets information about a specific [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore).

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

Imports a `File` from File Service to a [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore).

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

## Resources {#resources}

### FileSearchStore {#Resource:FileSearchStore}

A [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) is a collection of `Document`s.

**Properties:**

**name**: `string`

Output only. Immutable. Identifier. The [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) resource name. It is an ID (name excluding the "fileSearchStores/" prefix) that can contain up to 40 characters that are lowercase alphanumeric or dashes (-). It is output only. The unique name will be derived from `display_name` along with a 12 character random suffix. Example: `fileSearchStores/my-awesome-file-search-store-123a456b789c` If `display_name` is not provided, the name will be randomly generated.

**displayName**: `string`

Optional. The human-readable display name for the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). The display name must be no more than 512 characters in length, including spaces. Example: "Docs on Semantic Retriever"

**createTime**: `string`

Output only. The Timestamp of when the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) was created.

**updateTime**: `string`

Output only. The Timestamp of when the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) was last updated.

**activeDocumentsCount**: `string`

Output only. The number of documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) that are active and ready for retrieval.

**pendingDocumentsCount**: `string`

Output only. The number of documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) that are being processed.

**failedDocumentsCount**: `string`

Output only. The number of documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) that have failed processing.

**sizeBytes**: `string`

Output only. The size of raw bytes ingested into the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). This is the total size of all the documents in the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore).

**embeddingModel**: `string`

Optional. The embedding model to use for the [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore). The model's resource name. This serves as an ID for the Model to use. Format: `models/{model}`. If not specified, the default embedding model will be used.

