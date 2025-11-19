# Documentation: relevant-node.tsx

**Path**: `web/src/pages/agent/canvas/node/relevant-node.tsx`  
**Lines**: 74  
**Size**: 2120 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Handle, NodeProps, Position } from '@xyflow/react';
import { Flex } from 'antd';
import classNames from 'classnames';
import { RightHandleStyle } from './handle-icon';

import { useTheme } from '@/components/theme-provider';
import { IRelevantNode } from '@/interfaces/database/flow';
import { get } from 'lodash';
import { memo } from 'react';
import { useReplaceIdWithName } from '../../hooks';
import styles from './index.less';
import NodeHeader from './node-header';

function InnerRelevantNode({ id, data, selected }: NodeProps<IRelevantNode>) {
  const yes = get(data, 'form.yes');
  const no = get(data, 'form.no');
  const replaceIdWithName = useReplaceIdWithName();
  const { theme } = useTheme();
  return (
    <section
      className={classNames(
        styles.logicNode,
        theme === 'dark' ? styles.dark : '',
        {
          [styles.selectedNode]: selected,
        },
      )}
    >
      <Handle
        type="target"
        position={Position.Left}
        isConnectable
        className={styles.handle}
        id={'a'}
      ></Handle>
      <Handle
        type="source"
        position={Position.Right}
        isConnectable
        className={styles.handle}
        id={'yes'}
        style={{ ...RightHandleStyle, top: 57 + 20 }}
      ></Handle>
      <Handle
        type="source"
        position={Position.Right}
        isConnectable
        className={styles.handle}
        id={'no'}
        style={{ ...RightHandleStyle, top: 115 + 20 }}
      ></Handle>
      <NodeHeader
        id={id}
        name={data.name}
        label={data.label}
        className={styles.nodeHeader}
      ></NodeHeader>

      <Flex vertical gap={10}>
        <Flex vertical>
          <div className={styles.relevantLabel}>Yes</div>
          <div className={styles.nodeText}>{replaceIdWithName(yes)}</div>
        </Flex>
        <Flex vertical>
          <div className={styles.relevantLabel}>No</div>
          <div className={styles.nodeText}>{replaceIdWithName(no)}</div>
        </Flex>
      </Flex>
    </section>
  );
}

export const RelevantNode = memo(InnerRelevantNode);

```

## Overview

**Imports** (11 total):
```typescript
import { Handle, NodeProps, Position } from '@xyflow/react';
import { Flex } from 'antd';
import classNames from 'classnames';
import { RightHandleStyle } from './handle-icon';
import { useTheme } from '@/components/theme-provider';
import { IRelevantNode } from '@/interfaces/database/flow';
import { get } from 'lodash';
import { memo } from 'react';
import { useReplaceIdWithName } from '../../hooks';
import styles from './index.less';
import NodeHeader from './node-header';
```

**Functions/Constants** (5): InnerRelevantNode, yes, no, replaceIdWithName, RelevantNode


## Detailed Component Walkthrough

### `InnerRelevantNode`
**Type**: Function/Component
**Parameters**: `{ id, data, selected }: NodeProps<IRelevantNode>`


## Dependencies and Relationships

**External Dependencies** (7): @xyflow/react, antd, classnames, @/components/theme-provider, @/interfaces/database/flow, lodash, react
**Relative Imports** (4): ./handle-icon, ../../hooks, ./index.less, ./node-header

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_relevant-node.tsx`, `relevant-node_test.tsx`