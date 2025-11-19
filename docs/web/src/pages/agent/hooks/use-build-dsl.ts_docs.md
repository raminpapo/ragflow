# File Documentation: use-build-dsl.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-build-dsl.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,842 bytes (1.80 KB)
- **Lines**: 60
- **Words**: 145
- **Characters**: 1,842
- **Last Modified**: 2025-11-19T02:13:24.660587
- **Extension**: `.ts`

## Original Source

```typescript
import { useFetchAgent } from '@/hooks/use-agent-request';
import { GlobalVariableType } from '@/interfaces/database/agent';
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { useCallback } from 'react';
import { Operator } from '../constant';
import useGraphStore from '../store';
import { buildDslComponentsByGraph, buildDslGlobalVariables } from '../utils';

export const useBuildDslData = () => {
  const { data } = useFetchAgent();
  const { nodes, edges } = useGraphStore((state) => state);

  const buildDslData = useCallback(
    (
      currentNodes?: RAGFlowNodeType[],
      otherParam?: { globalVariables: Record<string, GlobalVariableType> },
    ) => {
      const nodesToProcess = currentNodes ?? nodes;

      // Filter out placeholder nodes and related edges
      const filteredNodes = nodesToProcess.filter(
        (node) => node.data?.label !== Operator.Placeholder,
      );

      const filteredEdges = edges.filter((edge) => {
        const sourceNode = nodesToProcess.find(
          (node) => node.id === edge.source,
        );
        const targetNode = nodesToProcess.find(
          (node) => node.id === edge.target,
        );
        return (
          sourceNode?.data?.label !== Operator.Placeholder &&
          targetNode?.data?.label !== Operator.Placeholder
        );
      });

      const dslComponents = buildDslComponentsByGraph(
        filteredNodes,
        filteredEdges,
        data.dsl.components,
      );

      const globalVariables = buildDslGlobalVariables(
        data.dsl,
        otherParam?.globalVariables,
      );
      return {
        ...data.dsl,
        ...globalVariables,
        graph: { nodes: filteredNodes, edges: filteredEdges },
        components: dslComponents,
      };
    },
    [data.dsl, edges, nodes],
  );

  return { buildDslData };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-build-dsl.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useBuildDslData
**Imports** (7): @/hooks/use-agent-request, @/interfaces/database/agent, @/interfaces/database/flow, react, ../constant, ../store, ../utils

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../constant`
- `../store`
- `../utils`
- `@/hooks/use-agent-request`
- `@/interfaces/database/agent`
- `@/interfaces/database/flow`
- `react`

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

- Potential test files: `web/src/pages/agent/hooks/use-build-dsl.ts`, `web/src/pages/agent/hooks/use-build-dsl.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [use-build-dsl.ts_kw.md](./use-build-dsl.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.515921*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
