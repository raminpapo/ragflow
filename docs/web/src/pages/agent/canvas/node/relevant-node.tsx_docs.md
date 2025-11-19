# File Documentation: relevant-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/relevant-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,120 bytes (2.07 KB)
- **Lines**: 74
- **Words**: 197
- **Characters**: 2,120
- **Last Modified**: 2025-11-19T02:13:24.574586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/relevant-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): RelevantNode
**Imports** (11): @xyflow/react, antd, classnames, ./handle-icon, @/components/theme-provider, @/interfaces/database/flow, lodash, react, ../../hooks, ./index.less, ./node-header

## Detailed Component Breakdown

### Component/Function: `InnerRelevantNode`

### Component/Function: `RelevantNode`


## Dependencies & Imports

- `../../hooks`
- `./handle-icon`
- `./index.less`
- `./node-header`
- `@/components/theme-provider`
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

- Potential test files: `web/src/pages/agent/canvas/node/relevant-node.tsx`, `web/src/pages/agent/canvas/node/relevant-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [relevant-node.tsx_kw.md](./relevant-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.741984*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
