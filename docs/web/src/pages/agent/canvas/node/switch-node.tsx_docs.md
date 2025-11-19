# File Documentation: switch-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/switch-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 4,062 bytes (3.97 KB)
- **Lines**: 113
- **Words**: 351
- **Characters**: 4,062
- **Last Modified**: 2025-11-19T02:13:24.575586
- **Extension**: `.tsx`

## Original Source

```tsx
import { Card, CardContent } from '@/components/ui/card';
import { SwitchOperatorOptions } from '@/constants/agent';
import { LogicalOperatorIcon } from '@/hooks/logic-hooks/use-build-operator-options';
import { ISwitchCondition, ISwitchNode } from '@/interfaces/database/flow';
import { NodeProps, Position } from '@xyflow/react';
import { memo, useCallback } from 'react';
import { useGetVariableLabelOrTypeByValue } from '../../hooks/use-get-begin-query';
import { CommonHandle, LeftEndHandle } from './handle';
import { RightHandleStyle } from './handle-icon';
import NodeHeader from './node-header';
import { NodeWrapper } from './node-wrapper';
import { ToolBar } from './toolbar';
import { useBuildSwitchHandlePositions } from './use-build-switch-handle-positions';

const getConditionKey = (idx: number, length: number) => {
  if (idx === 0 && length !== 1) {
    return 'If';
  } else if (idx === length - 1) {
    return 'Else';
  }

  return 'ElseIf';
};

const ConditionBlock = ({
  condition,
  nodeId,
}: { condition: ISwitchCondition } & { nodeId: string }) => {
  const items = condition?.items ?? [];
  const { getLabel } = useGetVariableLabelOrTypeByValue(nodeId);

  const renderOperatorIcon = useCallback((operator?: string) => {
    const item = SwitchOperatorOptions.find((x) => x.value === operator);
    if (item) {
      return (
        <LogicalOperatorIcon
          icon={item?.icon}
          value={item?.value}
        ></LogicalOperatorIcon>
      );
    }
    return <></>;
  }, []);

  return (
    <Card className="bg-bg-card border-transparent rounded-md">
      <CardContent className="p-0 divide-y divide-background-card">
        {items.map((x, idx) => (
          <div key={idx}>
            <section className="flex justify-between gap-2 items-center text-xs p-1">
              <div className="flex-1 truncate text-accent-primary">
                {getLabel(x?.cpn_id)}
              </div>
              <span>{renderOperatorIcon(x?.operator)}</span>
              <div className="flex-1 truncate">{x?.value}</div>
            </section>
          </div>
        ))}
      </CardContent>
    </Card>
  );
};

function InnerSwitchNode({ id, data, selected }: NodeProps<ISwitchNode>) {
  const { positions } = useBuildSwitchHandlePositions({ data, id });
  return (
    <ToolBar selected={selected} id={id} label={data.label} showRun={false}>
      <NodeWrapper selected={selected}>
        <LeftEndHandle></LeftEndHandle>
        <NodeHeader id={id} name={data.name} label={data.label}></NodeHeader>
        <section className="gap-2.5 flex flex-col">
          {positions.map((position, idx) => {
            return (
              <div key={idx}>
                <section className="flex flex-col text-xs">
                  <div className="text-right">
                    <span>{getConditionKey(idx, positions.length)}</span>
                    <div className="text-text-secondary">
                      {idx < positions.length - 1 && position.text}
                    </div>
                  </div>
                  <span className="text-accent-primary">
                    {idx < positions.length - 1 &&
                      position.condition?.logical_operator?.toUpperCase()}
                  </span>
                  {position.condition && (
                    <ConditionBlock
                      condition={position.condition}
                      nodeId={id}
                    ></ConditionBlock>
                  )}
                </section>
                <CommonHandle
                  key={position.text}
                  id={position.text}
                  type="source"
                  position={Position.Right}
                  isConnectable
                  style={{ ...RightHandleStyle, top: position.top }}
                  nodeId={id}
                  isConnectableEnd={false}
                ></CommonHandle>
              </div>
            );
          })}
        </section>
      </NodeWrapper>
    </ToolBar>
  );
}

export const SwitchNode = memo(InnerSwitchNode);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/switch-node.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (1): SwitchNode
**Imports** (13): @/components/ui/card, @/constants/agent, @/hooks/logic-hooks/use-build-operator-options, @/interfaces/database/flow, @xyflow/react, react, ../../hooks/use-get-begin-query, ./handle, ./handle-icon, ./node-header, ./node-wrapper, ./toolbar, ./use-build-switch-handle-positions

## Detailed Component Breakdown

### Component/Function: `ConditionBlock`

### Component/Function: `InnerSwitchNode`

### Component/Function: `SwitchNode`


## Dependencies & Imports

- `../../hooks/use-get-begin-query`
- `./handle-icon`
- `./handle`
- `./node-header`
- `./node-wrapper`
- `./toolbar`
- `./use-build-switch-handle-positions`
- `@/components/ui/card`
- `@/constants/agent`
- `@/hooks/logic-hooks/use-build-operator-options`
- `@/interfaces/database/flow`
- `@xyflow/react`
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

- Potential test files: `web/src/pages/agent/canvas/node/switch-node.tsx`, `web/src/pages/agent/canvas/node/switch-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

18 keywords identified. See [switch-node.tsx_kw.md](./switch-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.763410*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
