# Documentation: use-delete-graph.ts

**Path**: `web/src/pages/add-knowledge/components/knowledge-graph/use-delete-graph.ts`  
**Lines**: 22  
**Size**: 669 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import {
  useKnowledgeBaseId,
  useRemoveKnowledgeGraph,
} from '@/hooks/knowledge-hooks';
import { useCallback } from 'react';
import { useNavigate } from 'umi';

export function useDeleteKnowledgeGraph() {
  const { removeKnowledgeGraph, loading } = useRemoveKnowledgeGraph();
  const navigate = useNavigate();
  const knowledgeBaseId = useKnowledgeBaseId();

  const handleDeleteKnowledgeGraph = useCallback(async () => {
    const ret = await removeKnowledgeGraph();
    if (ret === 0) {
      navigate(`/knowledge/dataset?id=${knowledgeBaseId}`);
    }
  }, [knowledgeBaseId, navigate, removeKnowledgeGraph]);

  return { handleDeleteKnowledgeGraph, loading };
}

```

## Overview

**Imports** (3 total):
```typescript
import {
import { useCallback } from 'react';
import { useNavigate } from 'umi';
```

**Functions/Constants** (5): useDeleteKnowledgeGraph, navigate, knowledgeBaseId, handleDeleteKnowledgeGraph, ret


## Detailed Component Walkthrough

### `useDeleteKnowledgeGraph`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): react, umi

**Related Files in `web/src/pages/add-knowledge/components/knowledge-graph/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-delete-graph.ts`, `use-delete-graph_test.ts`