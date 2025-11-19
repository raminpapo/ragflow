# Documentation: use-set-graph.ts

**Path**: `web/src/pages/agent/hooks/use-set-graph.ts`  
**Lines**: 18  
**Size**: 480 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { IGraph } from '@/interfaces/database/flow';
import { useCallback } from 'react';
import useGraphStore from '../store';

export const useSetGraphInfo = () => {
  const { setEdges, setNodes } = useGraphStore((state) => state);
  const setGraphInfo = useCallback(
    ({ nodes = [], edges = [] }: IGraph) => {
      if (nodes.length || edges.length) {
        setNodes(nodes);
        setEdges(edges);
      }
    },
    [setEdges, setNodes],
  );
  return setGraphInfo;
};

```

## Overview

**Imports** (3 total):
```typescript
import { IGraph } from '@/interfaces/database/flow';
import { useCallback } from 'react';
import useGraphStore from '../store';
```

**Functions/Constants** (2): useSetGraphInfo, setGraphInfo


## Detailed Component Walkthrough

### `useSetGraphInfo`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/interfaces/database/flow, react
**Relative Imports** (1): ../store

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-set-graph.ts`, `use-set-graph_test.ts`