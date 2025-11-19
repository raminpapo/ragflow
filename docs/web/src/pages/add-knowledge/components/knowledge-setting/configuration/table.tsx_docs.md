# Documentation: table.tsx

**Path**: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/table.tsx`  
**Lines**: 14  
**Size**: 308 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import PageRank from '@/components/page-rank';
import { ChunkMethodItem, EmbeddingModelItem } from './common-item';

export function TableConfiguration() {
  return (
    <>
      <EmbeddingModelItem></EmbeddingModelItem>
      <ChunkMethodItem></ChunkMethodItem>

      <PageRank></PageRank>
    </>
  );
}

```

## Overview

**Imports** (2 total):
```typescript
import PageRank from '@/components/page-rank';
import { ChunkMethodItem, EmbeddingModelItem } from './common-item';
```

**Functions/Constants** (1): TableConfiguration


## Detailed Component Walkthrough

### `TableConfiguration`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): @/components/page-rank
**Relative Imports** (1): ./common-item

**Related Files in `web/src/pages/add-knowledge/components/knowledge-setting/configuration/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_table.tsx`, `table_test.tsx`