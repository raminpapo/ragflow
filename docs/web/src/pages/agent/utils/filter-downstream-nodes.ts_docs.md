# Documentation: filter-downstream-nodes.ts

**Path**: `web/src/pages/agent/utils/filter-downstream-nodes.ts`  
**Lines**: 64  
**Size**: 1652 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { Edge } from '@xyflow/react';
import { NodeHandleId } from '../constant';

// Get all downstream node ids
export function filterAllDownstreamNodeIds(
  edges: Edge[],
  nodeIds: string[],
  predicate: (edge: Edge) => boolean,
) {
  return nodeIds.reduce<string[]>((pre, nodeId) => {
    const currentEdges = edges.filter(
      (x) => x.source === nodeId && predicate(x),
    );

    const downstreamNodeIds: string[] = currentEdges.map((x) => x.target);

    const ids = downstreamNodeIds.concat(
      filterAllDownstreamNodeIds(edges, downstreamNodeIds, predicate),
    );

    ids.forEach((x) => {
      if (pre.every((y) => y !== x)) {
        pre.push(x);
      }
    });

    return pre;
  }, []);
}

// Get all downstream agent and tool operators of the current agent operator
export function filterAllDownstreamAgentAndToolNodeIds(
  edges: Edge[],
  nodeIds: string[],
) {
  return filterAllDownstreamNodeIds(
    edges,
    nodeIds,
    (edge: Edge) =>
      edge.sourceHandle === NodeHandleId.AgentBottom ||
      edge.sourceHandle === NodeHandleId.Tool,
  );
}

// Get all downstream agent operators of the current agent operator
export function filterAllDownstreamAgentNodeIds(
  edges: Edge[],
  nodeIds: string[],
) {
  return filterAllDownstreamNodeIds(
    edges,
    nodeIds,
    (edge: Edge) => edge.sourceHandle === NodeHandleId.AgentBottom,
  );
}
// The direct child agent node of the current node
export function filterDownstreamAgentNodeIds(edges: Edge[], nodeId?: string) {
  return edges
    .filter(
      (x) => x.source === nodeId && x.sourceHandle === NodeHandleId.AgentBottom,
    )
    .map((x) => x.target);
}

```

## Overview

**Imports** (2 total):
```typescript
import { Edge } from '@xyflow/react';
import { NodeHandleId } from '../constant';
```

**Functions/Constants** (7): filterAllDownstreamNodeIds, currentEdges, downstreamNodeIds, ids, filterAllDownstreamAgentAndToolNodeIds, filterAllDownstreamAgentNodeIds, filterDownstreamAgentNodeIds


## Detailed Component Walkthrough

### `filterAllDownstreamNodeIds`
**Type**: Function/Component
**Parameters**: `
  edges: Edge[],
  nodeIds: string[],
  predicate: (edge: Edge`

### `filterAllDownstreamAgentAndToolNodeIds`
**Type**: Function/Component
**Parameters**: `
  edges: Edge[],
  nodeIds: string[],
`

### `filterAllDownstreamAgentNodeIds`
**Type**: Function/Component
**Parameters**: `
  edges: Edge[],
  nodeIds: string[],
`

### `filterDownstreamAgentNodeIds`
**Type**: Function/Component
**Parameters**: `edges: Edge[], nodeId?: string`


## Dependencies and Relationships

**External Dependencies** (1): @xyflow/react
**Relative Imports** (1): ../constant

**Related Files in `web/src/pages/agent/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_filter-downstream-nodes.ts`, `filter-downstream-nodes_test.ts`