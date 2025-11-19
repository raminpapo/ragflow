# File Documentation: filter-downstream-nodes.ts

## File Metadata
- **Path**: `web/src/pages/agent/utils/filter-downstream-nodes.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,652 bytes (1.61 KB)
- **Lines**: 64
- **Words**: 162
- **Characters**: 1,652
- **Last Modified**: 2025-11-19T02:13:24.678587
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/utils/filter-downstream-nodes.ts`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (4): filterAllDownstreamNodeIds, filterAllDownstreamAgentAndToolNodeIds, filterAllDownstreamAgentNodeIds, filterDownstreamAgentNodeIds
**Imports** (2): @xyflow/react, ../constant

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../constant`
- `@xyflow/react`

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

- Potential test files: `web/src/pages/agent/utils/filter-downstream-nodes.ts`, `web/src/pages/agent/utils/filter-downstream-nodes.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [filter-downstream-nodes.ts_kw.md](./filter-downstream-nodes.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.750263*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
