# File Documentation: knowledge-graph.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/knowledge-graph.tsx`
- **Type**: TypeScript React Component
- **Size**: 640 bytes (0.62 KB)
- **Lines**: 23
- **Words**: 50
- **Characters**: 640
- **Last Modified**: 2025-11-19T02:13:24.539585
- **Extension**: `.tsx`

## Original Source

```tsx
import Delimiter from '@/components/delimiter';
import EntityTypesItem from '@/components/entity-types-item';
import MaxTokenNumber from '@/components/max-token-number';
import PageRank from '@/components/page-rank';
import { ChunkMethodItem, EmbeddingModelItem } from './common-item';

export function KnowledgeGraphConfiguration() {
  return (
    <>
      <EmbeddingModelItem></EmbeddingModelItem>
      <ChunkMethodItem></ChunkMethodItem>

      <PageRank></PageRank>

      <>
        <EntityTypesItem></EntityTypesItem>
        <MaxTokenNumber max={8192 * 2}></MaxTokenNumber>
        <Delimiter></Delimiter>
      </>
    </>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-setting/configuration/knowledge-graph.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): KnowledgeGraphConfiguration
**Imports** (5): @/components/delimiter, @/components/entity-types-item, @/components/max-token-number, @/components/page-rank, ./common-item

## Detailed Component Breakdown

### Component/Function: `KnowledgeGraphConfiguration`


## Dependencies & Imports

- `./common-item`
- `@/components/delimiter`
- `@/components/entity-types-item`
- `@/components/max-token-number`
- `@/components/page-rank`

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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/knowledge-graph.tsx`, `web/src/pages/add-knowledge/components/knowledge-setting/configuration/knowledge-graph.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [knowledge-graph.tsx_kw.md](./knowledge-graph.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.402247*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
