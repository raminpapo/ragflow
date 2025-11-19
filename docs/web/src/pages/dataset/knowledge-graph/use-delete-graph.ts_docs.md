# Documentation: use-delete-graph.ts

**Path**: `web/src/pages/dataset/knowledge-graph/use-delete-graph.ts`  
**Lines**: 20  
**Size**: 690 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useRemoveKnowledgeGraph } from '@/hooks/use-knowledge-request';
import { useCallback } from 'react';
import { useParams } from 'umi';

export function useDeleteKnowledgeGraph() {
  const { removeKnowledgeGraph, loading } = useRemoveKnowledgeGraph();
  const { navigateToDataset } = useNavigatePage();
  const { id } = useParams();

  const handleDeleteKnowledgeGraph = useCallback(async () => {
    const ret = await removeKnowledgeGraph();
    if (ret === 0 && id) {
      navigateToDataset(id)();
    }
  }, [id, navigateToDataset, removeKnowledgeGraph]);

  return { handleDeleteKnowledgeGraph, loading };
}

```

## Overview

**Imports** (4 total):
```typescript
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useRemoveKnowledgeGraph } from '@/hooks/use-knowledge-request';
import { useCallback } from 'react';
import { useParams } from 'umi';
```

**Functions/Constants** (3): useDeleteKnowledgeGraph, handleDeleteKnowledgeGraph, ret


## Detailed Component Walkthrough

### `useDeleteKnowledgeGraph`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/logic-hooks/navigate-hooks, @/hooks/use-knowledge-request, react, umi

**Related Files in `web/src/pages/dataset/knowledge-graph/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-delete-graph.ts`, `use-delete-graph_test.ts`