# File Documentation: splitter-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/splitter-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,705 bytes (1.67 KB)
- **Lines**: 59
- **Words**: 144
- **Characters**: 1,705
- **Last Modified**: 2025-11-19T02:13:24.575586
- **Extension**: `.tsx`

## Original Source

```tsx
import { IRagNode } from '@/interfaces/database/flow';
import { NodeProps, Position } from '@xyflow/react';
import { PropsWithChildren, memo } from 'react';
import { NodeHandleId, Operator } from '../../constant';
import OperatorIcon from '../../operator-icon';
import { LabelCard } from './card';
import { CommonHandle } from './handle';
import { LeftHandleStyle, RightHandleStyle } from './handle-icon';
import NodeHeader from './node-header';
import { NodeWrapper } from './node-wrapper';
import { ToolBar } from './toolbar';

type RagNodeProps = NodeProps<IRagNode> & PropsWithChildren;
function InnerSplitterNode({
  id,
  data,
  isConnectable = true,
  selected,
}: RagNodeProps) {
  return (
    <ToolBar
      selected={selected}
      id={id}
      label={data.label}
      showCopy={false}
      showRun={false}
    >
      <NodeWrapper selected={selected}>
        <CommonHandle
          id={NodeHandleId.End}
          type="target"
          position={Position.Left}
          isConnectable={isConnectable}
          style={LeftHandleStyle}
          nodeId={id}
        ></CommonHandle>
        <CommonHandle
          type="source"
          position={Position.Right}
          isConnectable={isConnectable}
          id={NodeHandleId.Start}
          style={RightHandleStyle}
          nodeId={id}
          isConnectableEnd={false}
        ></CommonHandle>
        <NodeHeader
          id={id}
          name={'Chunker'}
          label={data.label}
          icon={<OperatorIcon name={Operator.Splitter}></OperatorIcon>}
        ></NodeHeader>
        <LabelCard>{data.name}</LabelCard>
      </NodeWrapper>
    </ToolBar>
  );
}

export const SplitterNode = memo(InnerSplitterNode);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/splitter-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): SplitterNode
**Imports** (11): @/interfaces/database/flow, @xyflow/react, react, ../../constant, ../../operator-icon, ./card, ./handle, ./handle-icon, ./node-header, ./node-wrapper, ./toolbar

## Detailed Component Breakdown

### Component/Function: `InnerSplitterNode`

### Component/Function: `SplitterNode`


## Dependencies & Imports

- `../../constant`
- `../../operator-icon`
- `./card`
- `./handle-icon`
- `./handle`
- `./node-header`
- `./node-wrapper`
- `./toolbar`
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

- Potential test files: `web/src/pages/agent/canvas/node/splitter-node.tsx`, `web/src/pages/agent/canvas/node/splitter-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

14 keywords identified. See [splitter-node.tsx_kw.md](./splitter-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.759617*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
