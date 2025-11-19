# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/agent-form/tool-popover/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,695 bytes (2.63 KB)
- **Lines**: 88
- **Words**: 221
- **Characters**: 2,695
- **Last Modified**: 2025-11-19T02:13:24.587586
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  Popover,
  PopoverContent,
  PopoverTrigger,
} from '@/components/ui/popover';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Operator } from '@/pages/agent/constant';
import { AgentFormContext, AgentInstanceContext } from '@/pages/agent/context';
import useGraphStore from '@/pages/agent/store';
import { Position } from '@xyflow/react';
import { t } from 'i18next';
import { PropsWithChildren, useCallback, useContext, useEffect } from 'react';
import { useGetAgentMCPIds, useGetAgentToolNames } from '../use-get-tools';
import { MCPCommand, ToolCommand } from './tool-command';
import { useUpdateAgentNodeMCP } from './use-update-mcp';
import { useUpdateAgentNodeTools } from './use-update-tools';

enum ToolType {
  Common = 'common',
  MCP = 'mcp',
}

export function ToolPopover({ children }: PropsWithChildren) {
  const { addCanvasNode } = useContext(AgentInstanceContext);
  const node = useContext(AgentFormContext);
  const { updateNodeTools } = useUpdateAgentNodeTools();
  const { toolNames } = useGetAgentToolNames();
  const deleteAgentToolNodeById = useGraphStore(
    (state) => state.deleteAgentToolNodeById,
  );
  const { mcpIds } = useGetAgentMCPIds();
  const { updateNodeMCP } = useUpdateAgentNodeMCP();

  const handleChange = useCallback(
    (value: string[]) => {
      if (Array.isArray(value) && node?.id) {
        updateNodeTools(value);
      }
    },
    [node?.id, updateNodeTools],
  );

  useEffect(() => {
    const total = toolNames.length + mcpIds.length;
    if (node?.id) {
      if (total > 0) {
        addCanvasNode(Operator.Tool, {
          position: Position.Bottom,
          nodeId: node?.id,
        })();
      } else {
        deleteAgentToolNodeById(node.id);
      }
    }
  }, [
    addCanvasNode,
    deleteAgentToolNodeById,
    mcpIds.length,
    node?.id,
    toolNames.length,
  ]);

  return (
    <Popover>
      <PopoverTrigger asChild>{children}</PopoverTrigger>
      <PopoverContent className="w-80 p-4">
        <Tabs defaultValue={ToolType.Common}>
          <TabsList>
            <TabsTrigger value={ToolType.Common}>
              {t('flow.builtIn')}
            </TabsTrigger>
            <TabsTrigger value={ToolType.MCP}>MCP</TabsTrigger>
          </TabsList>
          <TabsContent value={ToolType.Common}>
            <ToolCommand
              onChange={handleChange}
              value={toolNames}
            ></ToolCommand>
          </TabsContent>
          <TabsContent value={ToolType.MCP}>
            <MCPCommand value={mcpIds} onChange={updateNodeMCP}></MCPCommand>
          </TabsContent>
        </Tabs>
      </PopoverContent>
    </Popover>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/agent-form/tool-popover/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ToolPopover
**Imports** (11): @/components/ui/tabs, @/pages/agent/constant, @/pages/agent/context, @/pages/agent/store, @xyflow/react, i18next, react, ../use-get-tools, ./tool-command, ./use-update-mcp, ./use-update-tools

## Detailed Component Breakdown

### Component/Function: `ToolPopover`


## Dependencies & Imports

- `../use-get-tools`
- `./tool-command`
- `./use-update-mcp`
- `./use-update-tools`
- `@/components/ui/tabs`
- `@/pages/agent/constant`
- `@/pages/agent/context`
- `@/pages/agent/store`
- `@xyflow/react`
- `i18next`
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

- Potential test files: `web/src/pages/agent/form/agent-form/tool-popover/index.tsx`, `web/src/pages/agent/form/agent-form/tool-popover/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.889456*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
