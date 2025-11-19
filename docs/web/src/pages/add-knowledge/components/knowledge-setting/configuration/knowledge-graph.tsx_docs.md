# Documentation: knowledge-graph.tsx

**Path**: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/knowledge-graph.tsx`  
**Lines**: 23  
**Size**: 640 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (5 total):
```typescript
import Delimiter from '@/components/delimiter';
import EntityTypesItem from '@/components/entity-types-item';
import MaxTokenNumber from '@/components/max-token-number';
import PageRank from '@/components/page-rank';
import { ChunkMethodItem, EmbeddingModelItem } from './common-item';
```

**Functions/Constants** (1): KnowledgeGraphConfiguration


## Detailed Component Walkthrough

### `KnowledgeGraphConfiguration`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/components/delimiter, @/components/entity-types-item, @/components/max-token-number, @/components/page-rank
**Relative Imports** (1): ./common-item

**Related Files in `web/src/pages/add-knowledge/components/knowledge-setting/configuration/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_knowledge-graph.tsx`, `knowledge-graph_test.tsx`