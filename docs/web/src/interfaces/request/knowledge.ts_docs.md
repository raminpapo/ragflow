# Documentation: knowledge.ts

**Path**: `web/src/interfaces/request/knowledge.ts`  
**Lines**: 27  
**Size**: 546 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
export interface ITestRetrievalRequestBody {
  question: string;
  similarity_threshold: number;
  vector_similarity_weight: number;
  rerank_id?: string;
  top_k?: number;
  use_kg?: boolean;
  highlight?: boolean;
  kb_id?: string[];
}

export interface IFetchKnowledgeListRequestBody {
  owner_ids?: string[];
}

export interface IFetchKnowledgeListRequestParams {
  kb_id?: string;
  keywords?: string;
  page?: number;
  page_size?: number;
}

export interface IFetchDocumentListRequestBody {
  suffix?: string[];
  run_status?: string[];
}

```

## Overview

**Interfaces** (4): ITestRetrievalRequestBody, IFetchKnowledgeListRequestBody, IFetchKnowledgeListRequestParams, IFetchDocumentListRequestBody


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/interfaces/request/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_knowledge.ts`, `knowledge_test.ts`