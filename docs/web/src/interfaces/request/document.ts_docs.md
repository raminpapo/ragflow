# File Documentation: document.ts

## File Metadata
- **Path**: `web/src/interfaces/request/document.ts`
- **Type**: TypeScript Source Code
- **Size**: 420 bytes (0.41 KB)
- **Lines**: 19
- **Words**: 32
- **Characters**: 420
- **Last Modified**: 2025-11-19T02:13:24.497585
- **Extension**: `.ts`

## Original Source

```typescript
export interface IChangeParserConfigRequestBody {
  pages: number[][];
  chunk_token_num: number;
  layout_recognize: boolean;
  task_page_size: number;
}

export interface IChangeParserRequestBody {
  parser_id: string;
  pipeline_id: string;
  doc_id: string;
  parser_config: IChangeParserConfigRequestBody;
}

export interface IDocumentMetaRequestBody {
  documentId: string;
  meta: string; // json format string
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/interfaces/request/document.ts`.

## Structure Analysis

**Exports** (3): interface, interface, interface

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

- Potential test files: `web/src/interfaces/request/document.ts`, `web/src/interfaces/request/document.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [document.ts_kw.md](./document.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.992752*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
