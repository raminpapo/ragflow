# File Documentation: one.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/one.tsx`
- **Type**: TypeScript React Component
- **Size**: 814 bytes (0.79 KB)
- **Lines**: 31
- **Words**: 61
- **Characters**: 814
- **Last Modified**: 2025-11-19T02:13:24.540585
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  AutoKeywordsItem,
  AutoQuestionsItem,
} from '@/components/auto-keywords-item';
import LayoutRecognize from '@/components/layout-recognize';
import PageRank from '@/components/page-rank';
import GraphRagItems from '@/components/parse-configuration/graph-rag-items';
import { TagItems } from '../tag-item';
import { ChunkMethodItem, EmbeddingModelItem } from './common-item';

export function OneConfiguration() {
  return (
    <>
      <LayoutRecognize></LayoutRecognize>
      <EmbeddingModelItem></EmbeddingModelItem>
      <ChunkMethodItem></ChunkMethodItem>

      <PageRank></PageRank>

      <>
        <AutoKeywordsItem></AutoKeywordsItem>
        <AutoQuestionsItem></AutoQuestionsItem>
      </>

      <GraphRagItems marginBottom></GraphRagItems>

      <TagItems></TagItems>
    </>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-setting/configuration/one.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): OneConfiguration
**Imports** (5): @/components/layout-recognize, @/components/page-rank, @/components/parse-configuration/graph-rag-items, ../tag-item, ./common-item

## Detailed Component Breakdown

### Component/Function: `OneConfiguration`


## Dependencies & Imports

- `../tag-item`
- `./common-item`
- `@/components/layout-recognize`
- `@/components/page-rank`
- `@/components/parse-configuration/graph-rag-items`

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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/one.tsx`, `web/src/pages/add-knowledge/components/knowledge-setting/configuration/one.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [one.tsx_kw.md](./one.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.415994*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
