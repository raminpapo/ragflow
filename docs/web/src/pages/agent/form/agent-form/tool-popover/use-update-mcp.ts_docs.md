# File Documentation: use-update-mcp.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/agent-form/tool-popover/use-update-mcp.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,092 bytes (2.04 KB)
- **Lines**: 75
- **Words**: 193
- **Characters**: 2,092
- **Last Modified**: 2025-11-19T02:13:24.588586
- **Extension**: `.ts`

## Original Source

```typescript
import { useListMcpServer } from '@/hooks/use-mcp-request';
import { IAgentForm } from '@/interfaces/database/agent';
import { AgentFormContext } from '@/pages/agent/context';
import useGraphStore from '@/pages/agent/store';
import { get } from 'lodash';
import { useCallback, useContext, useMemo } from 'react';

export function useGetNodeMCP() {
  const node = useContext(AgentFormContext);

  return useMemo(() => {
    const mcp: IAgentForm['mcp'] = get(node, 'data.form.mcp');
    return mcp;
  }, [node]);
}

export function useUpdateAgentNodeMCP() {
  const { updateNodeForm } = useGraphStore((state) => state);
  const node = useContext(AgentFormContext);
  const mcpList = useGetNodeMCP();
  const { data } = useListMcpServer();
  const mcpServers = data.mcp_servers;

  const findMcpTools = useCallback(
    (mcpId: string) => {
      const mcp = mcpServers.find((x) => x.id === mcpId);
      return mcp?.variables.tools;
    },
    [mcpServers],
  );

  const updateNodeMCP = useCallback(
    (value: string[]) => {
      if (node?.id) {
        const nextValue = value.reduce<IAgentForm['mcp']>((pre, cur) => {
          const mcp = mcpList.find((x) => x.mcp_id === cur);
          const tools = findMcpTools(cur);
          if (mcp) {
            pre.push(mcp);
          } else if (tools) {
            pre.push({
              mcp_id: cur,
              tools: {},
            });
          }
          return pre;
        }, []);

        updateNodeForm(node?.id, nextValue, ['mcp']);
      }
    },
    [node?.id, updateNodeForm, mcpList, findMcpTools],
  );

  return { updateNodeMCP };
}

export function useDeleteAgentNodeMCP() {
  const { updateNodeForm } = useGraphStore((state) => state);
  const mcpList = useGetNodeMCP();
  const node = useContext(AgentFormContext);

  const deleteNodeMCP = useCallback(
    (value: string) => () => {
      const nextMCP = mcpList.filter((x) => x.mcp_id !== value);
      if (node?.id) {
        updateNodeForm(node?.id, nextMCP, ['mcp']);
      }
    },
    [node?.id, mcpList, updateNodeForm],
  );

  return { deleteNodeMCP };
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/agent-form/tool-popover/use-update-mcp.ts`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (3): useGetNodeMCP, useUpdateAgentNodeMCP, useDeleteAgentNodeMCP
**Imports** (6): @/hooks/use-mcp-request, @/interfaces/database/agent, @/pages/agent/context, @/pages/agent/store, lodash, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/use-mcp-request`
- `@/interfaces/database/agent`
- `@/pages/agent/context`
- `@/pages/agent/store`
- `lodash`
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

- Potential test files: `web/src/pages/agent/form/agent-form/tool-popover/use-update-mcp.ts`, `web/src/pages/agent/form/agent-form/tool-popover/use-update-mcp.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

14 keywords identified. See [use-update-mcp.ts_kw.md](./use-update-mcp.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.897371*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
