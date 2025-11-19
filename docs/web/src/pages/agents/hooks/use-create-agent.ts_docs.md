# File Documentation: use-create-agent.ts

## File Metadata
- **Path**: `web/src/pages/agents/hooks/use-create-agent.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,752 bytes (2.69 KB)
- **Lines**: 110
- **Words**: 217
- **Characters**: 2,752
- **Last Modified**: 2025-11-19T02:13:24.681587
- **Extension**: `.ts`

## Original Source

```typescript
import { AgentCategory, Operator } from '@/constants/agent';
import { useSetModalState } from '@/hooks/common-hooks';
import { EmptyDsl, useSetAgent } from '@/hooks/use-agent-request';
import { DSL } from '@/interfaces/database/agent';

import { FileId, initialParserValues } from '@/pages/agent/constant';
import { useCallback } from 'react';
import { FlowType } from '../constant';
import { FormSchemaType } from '../create-agent-form';

export const DataflowEmptyDsl = {
  graph: {
    nodes: [
      {
        id: FileId,
        type: 'beginNode',
        position: {
          x: 50,
          y: 200,
        },
        data: {
          label: Operator.File,
          name: Operator.File,
        },
        sourcePosition: 'left',
        targetPosition: 'right',
      },
      {
        data: {
          form: initialParserValues,
          label: 'Parser',
          name: 'Parser_0',
        },
        dragging: false,
        id: 'Parser:HipSignsRhyme',
        measured: {
          height: 57,
          width: 200,
        },
        position: {
          x: 316.99524094206413,
          y: 195.39629819663406,
        },
        selected: true,
        sourcePosition: 'right',
        targetPosition: 'left',
        type: 'parserNode',
      },
    ],
    edges: [
      {
        id: 'xy-edge__Filestart-Parser:HipSignsRhymeend',
        source: FileId,
        sourceHandle: 'start',
        target: 'Parser:HipSignsRhyme',
        targetHandle: 'end',
      },
    ],
  },
  components: {
    [Operator.File]: {
      obj: {
        component_name: Operator.File,
        params: {},
      },
      downstream: [], // other edge target is downstream, edge source is current node id
      upstream: [], // edge source is upstream, edge target is current node id
    },
  },
  retrieval: [], // reference
  history: [],
  path: [],
  globals: {},
};

export function useCreateAgentOrPipeline() {
  const { loading, setAgent } = useSetAgent();
  const {
    visible: creatingVisible,
    hideModal: hideCreatingModal,
    showModal: showCreatingModal,
  } = useSetModalState();

  const handleCreateAgentOrPipeline = useCallback(
    async (data: FormSchemaType) => {
      const isAgent = data.type === FlowType.Agent;
      const ret = await setAgent({
        title: data.name,
        dsl: isAgent ? (EmptyDsl as DSL) : (DataflowEmptyDsl as DSL),
        canvas_category: isAgent
          ? AgentCategory.AgentCanvas
          : AgentCategory.DataflowCanvas,
      });

      if (ret.code === 0) {
        hideCreatingModal();
      }
    },
    [hideCreatingModal, setAgent],
  );

  return {
    loading: loading,
    creatingVisible,
    hideCreatingModal,
    showCreatingModal,
    handleCreateAgentOrPipeline,
  };
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agents/hooks/use-create-agent.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): DataflowEmptyDsl, useCreateAgentOrPipeline
**Imports** (8): @/constants/agent, @/hooks/common-hooks, @/hooks/use-agent-request, @/interfaces/database/agent, @/pages/agent/constant, react, ../constant, ../create-agent-form

## Detailed Component Breakdown

### Component/Function: `DataflowEmptyDsl`


## Dependencies & Imports

- `../constant`
- `../create-agent-form`
- `@/constants/agent`
- `@/hooks/common-hooks`
- `@/hooks/use-agent-request`
- `@/interfaces/database/agent`
- `@/pages/agent/constant`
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

- Potential test files: `web/src/pages/agents/hooks/use-create-agent.ts`, `web/src/pages/agents/hooks/use-create-agent.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

14 keywords identified. See [use-create-agent.ts_kw.md](./use-create-agent.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.799868*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
