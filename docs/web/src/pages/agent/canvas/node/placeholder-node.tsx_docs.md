# Documentation: placeholder-node.tsx

**Path**: `web/src/pages/agent/canvas/node/placeholder-node.tsx`  
**Lines**: 38  
**Size**: 1096 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { NodeProps, Position } from '@xyflow/react';
import { Skeleton } from 'antd';
import { memo } from 'react';
import { NodeHandleId } from '../../constant';
import { CommonHandle } from './handle';
import { LeftHandleStyle } from './handle-icon';
import { NodeWrapper } from './node-wrapper';

function InnerPlaceholderNode({ id, selected }: NodeProps) {
  return (
    <NodeWrapper selected={selected}>
      <CommonHandle
        type="target"
        position={Position.Left}
        isConnectable
        style={LeftHandleStyle}
        nodeId={id}
        id={NodeHandleId.End}
      ></CommonHandle>

      <section className="flex items-center gap-2">
        <Skeleton.Avatar
          active
          size={24}
          shape="square"
          style={{ backgroundColor: 'rgba(255,255,255,0.05)' }}
        />
      </section>

      <section className={'flex gap-2 flex-col'} style={{ marginTop: 10 }}>
        <Skeleton.Input active style={{ width: '100%', height: 30 }} />
      </section>
    </NodeWrapper>
  );
}

export const PlaceholderNode = memo(InnerPlaceholderNode);

```

## Overview

**Imports** (7 total):
```typescript
import { NodeProps, Position } from '@xyflow/react';
import { Skeleton } from 'antd';
import { memo } from 'react';
import { NodeHandleId } from '../../constant';
import { CommonHandle } from './handle';
import { LeftHandleStyle } from './handle-icon';
import { NodeWrapper } from './node-wrapper';
```

**Functions/Constants** (2): InnerPlaceholderNode, PlaceholderNode


## Detailed Component Walkthrough

### `InnerPlaceholderNode`
**Type**: Function/Component
**Parameters**: `{ id, selected }: NodeProps`


## Dependencies and Relationships

**External Dependencies** (3): @xyflow/react, antd, react
**Relative Imports** (4): ../../constant, ./handle, ./handle-icon, ./node-wrapper

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_placeholder-node.tsx`, `placeholder-node_test.tsx`