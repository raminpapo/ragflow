# File Documentation: delete-node.ts

## File Metadata
- **Path**: `web/src/pages/agent/utils/delete-node.ts`
- **Type**: TypeScript Source Code
- **Size**: 838 bytes (0.82 KB)
- **Lines**: 35
- **Words**: 72
- **Characters**: 838
- **Last Modified**: 2025-11-19T02:13:24.677587
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/utils/delete-node.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): deleteAllDownstreamAgentsAndTool
**Imports** (2): @xyflow/react, ./filter-downstream-nodes

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./filter-downstream-nodes`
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

- Potential test files: `web/src/pages/agent/utils/delete-node.ts`, `web/src/pages/agent/utils/delete-node.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [delete-node.ts_kw.md](./delete-node.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.742708*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
