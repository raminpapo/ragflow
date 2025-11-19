# File Documentation: knowledge.ts

## File Metadata
- **Path**: `web/src/interfaces/request/knowledge.ts`
- **Type**: TypeScript Source Code
- **Size**: 546 bytes (0.53 KB)
- **Lines**: 27
- **Words**: 42
- **Characters**: 546
- **Last Modified**: 2025-11-19T02:13:24.498585
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/interfaces/request/knowledge.ts`.

## Structure Analysis

**Exports** (4): interface, interface, interface, interface

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

No dependencies detected.

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

No specific performance or security concerns detected in automated analysis.

## Related Files

- Potential test files: `web/src/interfaces/request/knowledge.ts`, `web/src/interfaces/request/knowledge.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [knowledge.ts_kw.md](./knowledge.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.002282*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
