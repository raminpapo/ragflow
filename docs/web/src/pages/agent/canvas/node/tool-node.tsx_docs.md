# File Documentation: tool-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/tool-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,827 bytes (2.76 KB)
- **Lines**: 94
- **Words**: 243
- **Characters**: 2,827
- **Last Modified**: 2025-11-19T02:13:24.576586
- **Extension**: `.tsx`

## Original Source

```tsx
import { NodeCollapsible } from '@/components/collapse';
import { IAgentForm, IToolNode } from '@/interfaces/database/agent';
import { Handle, NodeProps, Position } from '@xyflow/react';
import { get } from 'lodash';
import { MouseEventHandler, memo, useCallback } from 'react';
import { NodeHandleId, Operator } from '../../constant';
import { ToolCard } from '../../form/agent-form/agent-tools';
import { useFindMcpById } from '../../hooks/use-find-mcp-by-id';
import OperatorIcon from '../../operator-icon';
import useGraphStore from '../../store';
import { NodeWrapper } from './node-wrapper';

function InnerToolNode({
  id,
  isConnectable = true,
  selected,
}: NodeProps<IToolNode>) {
  const { edges, getNode } = useGraphStore((state) => state);
  const upstreamAgentNodeId = edges.find((x) => x.target === id)?.source;
  const upstreamAgentNode = getNode(upstreamAgentNodeId);
  const { findMcpById } = useFindMcpById();

  const handleClick = useCallback(
    (operator: string): MouseEventHandler<HTMLLIElement> =>
      (e) => {
        if (operator === Operator.Code) {
          e.preventDefault();
          e.stopPropagation();
        }
      },
    [],
  );

  const tools: IAgentForm['tools'] = get(
    upstreamAgentNode,
    'data.form.tools',
    [],
  );

  const mcpList: IAgentForm['mcp'] = get(
    upstreamAgentNode,
    'data.form.mcp',
    [],
  );

  return (
    <NodeWrapper selected={selected}>
      <Handle
        id={NodeHandleId.End}
        type="target"
        position={Position.Top}
        isConnectable={isConnectable}
        className="!bg-accent-primary !size-2"
      ></Handle>
      <NodeCollapsible items={[tools, mcpList]}>
        {(x) => {
          if ('mcp_id' in x) {
            const mcp = x as unknown as IAgentForm['mcp'][number];
            return (
              <ToolCard
                key={mcp.mcp_id}
                onClick={handleClick(mcp.mcp_id)}
                className="cursor-pointer"
                data-tool={x.mcp_id}
              >
                {findMcpById(mcp.mcp_id)?.name}
              </ToolCard>
            );
          }

          const tool = x as unknown as IAgentForm['tools'][number];
          return (
            <ToolCard
              key={tool.component_name}
              onClick={handleClick(tool.component_name)}
              className="cursor-pointer"
              data-tool={tool.component_name}
            >
              <div className="flex gap-1 items-center pointer-events-none">
                <OperatorIcon
                  name={tool.component_name as Operator}
                ></OperatorIcon>
                {tool.component_name}
              </div>
            </ToolCard>
          );
        }}
      </NodeCollapsible>
    </NodeWrapper>
  );
}

export const ToolNode = memo(InnerToolNode);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/tool-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ToolNode
**Imports** (11): @/components/collapse, @/interfaces/database/agent, @xyflow/react, lodash, react, ../../constant, ../../form/agent-form/agent-tools, ../../hooks/use-find-mcp-by-id, ../../operator-icon, ../../store, ./node-wrapper

## Detailed Component Breakdown

### Component/Function: `InnerToolNode`

### Component/Function: `ToolNode`


## Dependencies & Imports

- `../../constant`
- `../../form/agent-form/agent-tools`
- `../../hooks/use-find-mcp-by-id`
- `../../operator-icon`
- `../../store`
- `./node-wrapper`
- `@/components/collapse`
- `@/interfaces/database/agent`
- `@xyflow/react`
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

- Potential test files: `web/src/pages/agent/canvas/node/tool-node.tsx`, `web/src/pages/agent/canvas/node/tool-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

14 keywords identified. See [tool-node.tsx_kw.md](./tool-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.774576*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
