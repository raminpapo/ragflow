# File Documentation: message-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/message-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,601 bytes (1.56 KB)
- **Lines**: 51
- **Words**: 141
- **Characters**: 1,601
- **Last Modified**: 2025-11-19T02:13:24.571586
- **Extension**: `.tsx`

## Original Source

```tsx
import { IMessageNode } from '@/interfaces/database/flow';
import { NodeProps } from '@xyflow/react';
import { Flex } from 'antd';
import classNames from 'classnames';
import { get } from 'lodash';
import { memo } from 'react';
import { LeftEndHandle } from './handle';
import styles from './index.less';
import NodeHeader from './node-header';
import { NodeWrapper } from './node-wrapper';
import { ToolBar } from './toolbar';

function InnerMessageNode({ id, data, selected }: NodeProps<IMessageNode>) {
  const messages: string[] = get(data, 'form.messages', []);
  return (
    <ToolBar selected={selected} id={id} label={data.label}>
      <NodeWrapper selected={selected}>
        <LeftEndHandle></LeftEndHandle>
        {/* <CommonHandle
          type="source"
          position={Position.Right}
          isConnectable={isConnectable}
          style={RightHandleStyle}
          id={NodeHandleId.Start}
          nodeId={id}
          isConnectableEnd={false}
        ></CommonHandle> */}
        <NodeHeader
          id={id}
          name={data.name}
          label={data.label}
          className={classNames({
            [styles.nodeHeader]: messages.length > 0,
          })}
        ></NodeHeader>
        <Flex vertical gap={8} className={styles.messageNodeContainer}>
          {messages.map((message, idx) => {
            return (
              <div className={styles.nodeText} key={idx}>
                {message}
              </div>
            );
          })}
        </Flex>
      </NodeWrapper>
    </ToolBar>
  );
}

export const MessageNode = memo(InnerMessageNode);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/message-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): MessageNode
**Imports** (11): @/interfaces/database/flow, @xyflow/react, antd, classnames, lodash, react, ./handle, ./index.less, ./node-header, ./node-wrapper, ./toolbar

## Detailed Component Breakdown

### Component/Function: `InnerMessageNode`

### Component/Function: `MessageNode`


## Dependencies & Imports

- `./handle`
- `./index.less`
- `./node-header`
- `./node-wrapper`
- `./toolbar`
- `@/interfaces/database/flow`
- `@xyflow/react`
- `antd`
- `classnames`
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

- Potential test files: `web/src/pages/agent/canvas/node/message-node.tsx`, `web/src/pages/agent/canvas/node/message-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [message-node.tsx_kw.md](./message-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.713404*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
