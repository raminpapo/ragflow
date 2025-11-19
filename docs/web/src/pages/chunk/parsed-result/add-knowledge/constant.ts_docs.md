# File Documentation: constant.ts

## File Metadata
- **Path**: `web/src/pages/chunk/parsed-result/add-knowledge/constant.ts`
- **Type**: TypeScript Source Code
- **Size**: 528 bytes (0.52 KB)
- **Lines**: 22
- **Words**: 43
- **Characters**: 528
- **Last Modified**: 2025-11-19T02:13:24.710587
- **Extension**: `.ts`

## Original Source

```typescript
import { KnowledgeRouteKey } from '@/constants/knowledge';

export const routeMap = {
  [KnowledgeRouteKey.Dataset]: 'Dataset',
  [KnowledgeRouteKey.Testing]: 'Retrieval testing',
  [KnowledgeRouteKey.Configuration]: 'Configuration',
};

export enum KnowledgeDatasetRouteKey {
  Chunk = 'chunk',
  File = 'file',
}

export const datasetRouteMap = {
  [KnowledgeDatasetRouteKey.Chunk]: 'Chunk',
  [KnowledgeDatasetRouteKey.File]: 'File Upload',
};

export * from '@/constants/knowledge';

export const TagRenameId = 'tagRename';

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/chunk/parsed-result/add-knowledge/constant.ts`.

## Structure Analysis

**Exports** (4): routeMap, enum, datasetRouteMap, TagRenameId
**Imports** (1): @/constants/knowledge

## Detailed Component Breakdown

### Component/Function: `TagRenameId`


## Dependencies & Imports

- `@/constants/knowledge`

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

- Potential test files: `web/src/pages/chunk/parsed-result/add-knowledge/constant.ts`, `web/src/pages/chunk/parsed-result/add-knowledge/constant.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [constant.ts_kw.md](./constant.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.058419*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
