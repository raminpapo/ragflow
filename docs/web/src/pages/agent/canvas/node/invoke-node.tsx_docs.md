# Documentation: invoke-node.tsx

**Path**: `web/src/pages/agent/canvas/node/invoke-node.tsx`  
**Lines**: 63  
**Size**: 1655 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useTheme } from '@/components/theme-provider';
import { IInvokeNode } from '@/interfaces/database/flow';
import { Handle, NodeProps, Position } from '@xyflow/react';
import { Flex } from 'antd';
import classNames from 'classnames';
import { get } from 'lodash';
import { memo } from 'react';
import { useTranslation } from 'react-i18next';
import { LeftHandleStyle, RightHandleStyle } from './handle-icon';
import styles from './index.less';
import NodeHeader from './node-header';

function InnerInvokeNode({
  id,
  data,
  isConnectable = true,
  selected,
}: NodeProps<IInvokeNode>) {
  const { t } = useTranslation();
  const { theme } = useTheme();
  const url = get(data, 'form.url');
  return (
    <section
      className={classNames(
        styles.ragNode,
        theme === 'dark' ? styles.dark : '',
        {
          [styles.selectedNode]: selected,
        },
      )}
    >
      <Handle
        id="c"
        type="source"
        position={Position.Left}
        isConnectable={isConnectable}
        className={styles.handle}
        style={LeftHandleStyle}
      ></Handle>
      <Handle
        type="source"
        position={Position.Right}
        isConnectable={isConnectable}
        className={styles.handle}
        id="b"
        style={RightHandleStyle}
      ></Handle>
      <NodeHeader
        id={id}
        name={data.name}
        label={data.label}
        className={styles.nodeHeader}
      ></NodeHeader>
      <Flex vertical>
        <div>{t('flow.url')}</div>
        <div className={styles.nodeText}>{url}</div>
      </Flex>
    </section>
  );
}

export const InvokeNode = memo(InnerInvokeNode);

```

## Overview

**Imports** (11 total):
```typescript
import { useTheme } from '@/components/theme-provider';
import { IInvokeNode } from '@/interfaces/database/flow';
import { Handle, NodeProps, Position } from '@xyflow/react';
import { Flex } from 'antd';
import classNames from 'classnames';
import { get } from 'lodash';
import { memo } from 'react';
import { useTranslation } from 'react-i18next';
import { LeftHandleStyle, RightHandleStyle } from './handle-icon';
import styles from './index.less';
import NodeHeader from './node-header';
```

**Functions/Constants** (3): InnerInvokeNode, url, InvokeNode


## Detailed Component Walkthrough

### `InnerInvokeNode`
**Type**: Function/Component
**Parameters**: `{
  id,
  data,
  isConnectable = true,
  selected,
}: NodeProps<IInvokeNode>`


## Dependencies and Relationships

**External Dependencies** (8): @/components/theme-provider, @/interfaces/database/flow, @xyflow/react, antd, classnames, lodash, react, react-i18next
**Relative Imports** (3): ./handle-icon, ./index.less, ./node-header

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_invoke-node.tsx`, `invoke-node_test.tsx`