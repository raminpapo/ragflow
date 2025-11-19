# Documentation: one.tsx

**Path**: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/one.tsx`  
**Lines**: 31  
**Size**: 814 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (6 total):
```typescript
import {
import LayoutRecognize from '@/components/layout-recognize';
import PageRank from '@/components/page-rank';
import GraphRagItems from '@/components/parse-configuration/graph-rag-items';
import { TagItems } from '../tag-item';
import { ChunkMethodItem, EmbeddingModelItem } from './common-item';
```

**Functions/Constants** (1): OneConfiguration


## Detailed Component Walkthrough

### `OneConfiguration`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/components/layout-recognize, @/components/page-rank, @/components/parse-configuration/graph-rag-items
**Relative Imports** (2): ../tag-item, ./common-item

**Related Files in `web/src/pages/add-knowledge/components/knowledge-setting/configuration/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_one.tsx`, `one_test.tsx`