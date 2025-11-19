# Documentation: delete-node.ts

**Path**: `web/src/pages/agent/utils/delete-node.ts`  
**Lines**: 35  
**Size**: 838 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { Edge } from '@xyflow/react';
import { filterAllDownstreamAgentAndToolNodeIds } from './filter-downstream-nodes';

// Delete all downstream agent and tool operators of the current agent operator
export function deleteAllDownstreamAgentsAndTool(
  nodeId: string,
  edges: Edge[],
) {
  const downstreamAgentAndToolNodeIds = filterAllDownstreamAgentAndToolNodeIds(
    edges,
    [nodeId],
  );

  const downstreamAgentAndToolEdges = downstreamAgentAndToolNodeIds.reduce<
    Edge[]
  >((pre, cur) => {
    const relatedEdges = edges.filter(
      (x) => x.source === cur || x.target === cur,
    );

    relatedEdges.forEach((x) => {
      if (!pre.some((y) => y.id !== x.id)) {
        pre.push(x);
      }
    });

    return pre;
  }, []);

  return {
    downstreamAgentAndToolNodeIds,
    downstreamAgentAndToolEdges,
  };
}

```

## Overview

**Imports** (2 total):
```typescript
import { Edge } from '@xyflow/react';
import { filterAllDownstreamAgentAndToolNodeIds } from './filter-downstream-nodes';
```

**Functions/Constants** (4): deleteAllDownstreamAgentsAndTool, downstreamAgentAndToolNodeIds, downstreamAgentAndToolEdges, relatedEdges


## Detailed Component Walkthrough

### `deleteAllDownstreamAgentsAndTool`
**Type**: Function/Component
**Parameters**: `
  nodeId: string,
  edges: Edge[],
`


## Dependencies and Relationships

**External Dependencies** (1): @xyflow/react
**Relative Imports** (1): ./filter-downstream-nodes

**Related Files in `web/src/pages/agent/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_delete-node.ts`, `delete-node_test.ts`