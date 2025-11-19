# File Documentation: invoke-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/invoke-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,655 bytes (1.62 KB)
- **Lines**: 63
- **Words**: 155
- **Characters**: 1,655
- **Last Modified**: 2025-11-19T02:13:24.569586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/invoke-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): InvokeNode
**Imports** (11): @/components/theme-provider, @/interfaces/database/flow, @xyflow/react, antd, classnames, lodash, react, react-i18next, ./handle-icon, ./index.less, ./node-header

## Detailed Component Breakdown

### Component/Function: `InnerInvokeNode`

### Component/Function: `InvokeNode`


## Dependencies & Imports

- `./handle-icon`
- `./index.less`
- `./node-header`
- `@/components/theme-provider`
- `@/interfaces/database/flow`
- `@xyflow/react`
- `antd`
- `classnames`
- `lodash`
- `react-i18next`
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

- Potential test files: `web/src/pages/agent/canvas/node/invoke-node.tsx`, `web/src/pages/agent/canvas/node/invoke-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [invoke-node.tsx_kw.md](./invoke-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.699429*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
