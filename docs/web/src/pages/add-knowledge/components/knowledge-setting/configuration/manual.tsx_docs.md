# File Documentation: manual.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/manual.tsx`
- **Type**: TypeScript React Component
- **Size**: 933 bytes (0.91 KB)
- **Lines**: 34
- **Words**: 69
- **Characters**: 933
- **Last Modified**: 2025-11-19T02:13:24.539585
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  AutoKeywordsItem,
  AutoQuestionsItem,
} from '@/components/auto-keywords-item';
import LayoutRecognize from '@/components/layout-recognize';
import PageRank from '@/components/page-rank';
import ParseConfiguration from '@/components/parse-configuration';
import GraphRagItems from '@/components/parse-configuration/graph-rag-items';
import { TagItems } from '../tag-item';
import { ChunkMethodItem, EmbeddingModelItem } from './common-item';

export function ManualConfiguration() {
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

      <ParseConfiguration></ParseConfiguration>

      <GraphRagItems marginBottom></GraphRagItems>

      <TagItems></TagItems>
    </>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-setting/configuration/manual.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ManualConfiguration
**Imports** (6): @/components/layout-recognize, @/components/page-rank, @/components/parse-configuration, @/components/parse-configuration/graph-rag-items, ../tag-item, ./common-item

## Detailed Component Breakdown

### Component/Function: `ManualConfiguration`


## Dependencies & Imports

- `../tag-item`
- `./common-item`
- `@/components/layout-recognize`
- `@/components/page-rank`
- `@/components/parse-configuration/graph-rag-items`
- `@/components/parse-configuration`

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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/manual.tsx`, `web/src/pages/add-knowledge/components/knowledge-setting/configuration/manual.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [manual.tsx_kw.md](./manual.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.408920*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
