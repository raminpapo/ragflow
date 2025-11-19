# File Documentation: placeholder-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/placeholder-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,096 bytes (1.07 KB)
- **Lines**: 38
- **Words**: 104
- **Characters**: 1,096
- **Last Modified**: 2025-11-19T02:13:24.573586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/placeholder-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): PlaceholderNode
**Imports** (7): @xyflow/react, antd, react, ../../constant, ./handle, ./handle-icon, ./node-wrapper

## Detailed Component Breakdown

### Component/Function: `InnerPlaceholderNode`

### Component/Function: `PlaceholderNode`


## Dependencies & Imports

- `../../constant`
- `./handle-icon`
- `./handle`
- `./node-wrapper`
- `@xyflow/react`
- `antd`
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

- Potential test files: `web/src/pages/agent/canvas/node/placeholder-node.tsx`, `web/src/pages/agent/canvas/node/placeholder-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [placeholder-node.tsx_kw.md](./placeholder-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.734224*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
