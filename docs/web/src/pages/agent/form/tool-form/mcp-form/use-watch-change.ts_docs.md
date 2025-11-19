# Documentation: use-watch-change.ts

**Path**: `web/src/pages/agent/form/tool-form/mcp-form/use-watch-change.ts`  
**Lines**: 48  
**Size**: 1427 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useGetMcpServer } from '@/hooks/use-mcp-request';
import useGraphStore from '@/pages/agent/store';
import { getAgentNodeMCP } from '@/pages/agent/utils';
import { pick } from 'lodash';
import { useEffect, useMemo } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';

export function useWatchFormChange(form?: UseFormReturn<any>) {
  let values = useWatch({ control: form?.control });
  const { clickedToolId, clickedNodeId, findUpstreamNodeById, updateNodeForm } =
    useGraphStore((state) => state);
  const { data } = useGetMcpServer(clickedToolId);

  const nextMCPTools = useMemo(() => {
    const mcpTools = data.variables?.tools || [];
    values = form?.getValues();

    return pick(mcpTools, values.items);
  }, [values, data?.variables]);

  useEffect(() => {
    const agentNode = findUpstreamNodeById(clickedNodeId);
    // Manually triggered form updates are synchronized to the canvas
    if (agentNode) {
      const agentNodeId = agentNode?.id;
      const mcpList = getAgentNodeMCP(agentNode);

      const nextMCP = mcpList.map((x) => {
        if (x.mcp_id === clickedToolId) {
          return {
            ...x,
            tools: nextMCPTools,
          };
        }
        return x;
      });

      updateNodeForm(agentNodeId, nextMCP, ['mcp']);
    }
  }, [
    clickedNodeId,
    clickedToolId,
    findUpstreamNodeById,
    nextMCPTools,
    updateNodeForm,
  ]);
}

```

## Overview

**Imports** (6 total):
```typescript
import { useGetMcpServer } from '@/hooks/use-mcp-request';
import useGraphStore from '@/pages/agent/store';
import { getAgentNodeMCP } from '@/pages/agent/utils';
import { pick } from 'lodash';
import { useEffect, useMemo } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
```

**Functions/Constants** (7): useWatchFormChange, nextMCPTools, mcpTools, agentNode, agentNodeId, mcpList, nextMCP


## Detailed Component Walkthrough

### `useWatchFormChange`
**Type**: Function/Component
**Parameters**: `form?: UseFormReturn<any>`


## Dependencies and Relationships

**External Dependencies** (6): @/hooks/use-mcp-request, @/pages/agent/store, @/pages/agent/utils, lodash, react, react-hook-form

**Related Files in `web/src/pages/agent/form/tool-form/mcp-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-watch-change.ts`, `use-watch-change_test.ts`