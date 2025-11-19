# Documentation: message-node.tsx

**Path**: `web/src/pages/agent/canvas/node/message-node.tsx`  
**Lines**: 51  
**Size**: 1601 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (11 total):
```typescript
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
```

**Functions/Constants** (3): InnerMessageNode, messages, MessageNode


## Detailed Component Walkthrough

### `InnerMessageNode`
**Type**: Function/Component
**Parameters**: `{ id, data, selected }: NodeProps<IMessageNode>`


## Dependencies and Relationships

**External Dependencies** (6): @/interfaces/database/flow, @xyflow/react, antd, classnames, lodash, react
**Relative Imports** (5): ./handle, ./index.less, ./node-header, ./node-wrapper, ./toolbar

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_message-node.tsx`, `message-node_test.tsx`