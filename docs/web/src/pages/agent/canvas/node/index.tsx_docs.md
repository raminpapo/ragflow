# Documentation: index.tsx

**Path**: `web/src/pages/agent/canvas/node/index.tsx`  
**Lines**: 48  
**Size**: 1398 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (10 total):
```typescript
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
```

**Type Definitions** (1): RagNodeProps

**Functions/Constants** (2): InnerRagNode, RagNode


## Detailed Component Walkthrough

### `InnerRagNode`
**Type**: Function/Component
**Parameters**: `{
  id,
  data,
  isConnectable = true,
  selected,
  children,
}: RagNodeProps`


## Dependencies and Relationships

**External Dependencies** (3): @/interfaces/database/flow, @xyflow/react, react
**Relative Imports** (7): ../../constant, ../../utils, ./handle, ./handle-icon, ./node-header, ./node-wrapper, ./toolbar

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`