# Documentation: use-build-dsl.ts

**Path**: `web/src/pages/agent/hooks/use-build-dsl.ts`  
**Lines**: 60  
**Size**: 1842 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (7 total):
```typescript
import { useFetchAgent } from '@/hooks/use-agent-request';
import { GlobalVariableType } from '@/interfaces/database/agent';
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { useCallback } from 'react';
import { Operator } from '../constant';
import useGraphStore from '../store';
import { buildDslComponentsByGraph, buildDslGlobalVariables } from '../utils';
```

**Functions/Constants** (9): useBuildDslData, buildDslData, nodesToProcess, filteredNodes, filteredEdges, sourceNode, targetNode, dslComponents, globalVariables


## Detailed Component Walkthrough

### `useBuildDslData`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/use-agent-request, @/interfaces/database/agent, @/interfaces/database/flow, react
**Relative Imports** (3): ../constant, ../store, ../utils

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-build-dsl.ts`, `use-build-dsl_test.ts`