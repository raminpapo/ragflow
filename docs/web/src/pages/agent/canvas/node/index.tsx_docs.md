# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,398 bytes (1.37 KB)
- **Lines**: 48
- **Words**: 122
- **Characters**: 1,398
- **Last Modified**: 2025-11-19T02:13:24.569586
- **Extension**: `.tsx`

## Original Source

```tsx
import { IRagNode } from '@/interfaces/database/flow';
import { NodeProps, Position } from '@xyflow/react';
import { PropsWithChildren, memo } from 'react';
import { NodeHandleId } from '../../constant';
import { needsSingleStepDebugging, showCopyIcon } from '../../utils';
import { CommonHandle, LeftEndHandle } from './handle';
import { RightHandleStyle } from './handle-icon';
import NodeHeader from './node-header';
import { NodeWrapper } from './node-wrapper';
import { ToolBar } from './toolbar';

type RagNodeProps = NodeProps<IRagNode> & PropsWithChildren;

function InnerRagNode({
  id,
  data,
  isConnectable = true,
  selected,
  children,
}: RagNodeProps) {
  return (
    <ToolBar
      selected={selected}
      id={id}
      label={data.label}
      showRun={needsSingleStepDebugging(data.label)}
      showCopy={showCopyIcon(data.label)}
    >
      <NodeWrapper selected={selected}>
        <LeftEndHandle></LeftEndHandle>
        <CommonHandle
          type="source"
          position={Position.Right}
          isConnectable={isConnectable}
          id={NodeHandleId.Start}
          style={RightHandleStyle}
          nodeId={id}
          isConnectableEnd={false}
        ></CommonHandle>
        <NodeHeader id={id} name={data.name} label={data.label}></NodeHeader>
        {children}
      </NodeWrapper>
    </ToolBar>
  );
}

export const RagNode = memo(InnerRagNode);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): RagNode
**Imports** (10): @/interfaces/database/flow, @xyflow/react, react, ../../constant, ../../utils, ./handle, ./handle-icon, ./node-header, ./node-wrapper, ./toolbar

## Detailed Component Breakdown

### Component/Function: `InnerRagNode`

### Component/Function: `RagNode`


## Dependencies & Imports

- `../../constant`
- `../../utils`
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

- Potential test files: `web/src/pages/agent/canvas/node/index.tsx`, `web/src/pages/agent/canvas/node/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.695396*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
