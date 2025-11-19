# File Documentation: template-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/template-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,139 bytes (2.09 KB)
- **Lines**: 79
- **Words**: 186
- **Characters**: 2,139
- **Last Modified**: 2025-11-19T02:13:24.576586
- **Extension**: `.tsx`

## Original Source

```tsx
import { useTheme } from '@/components/theme-provider';
import { Handle, NodeProps, Position } from '@xyflow/react';
import { Flex } from 'antd';
import classNames from 'classnames';
import { get } from 'lodash';
import { useGetComponentLabelByValue } from '../../hooks/use-get-begin-query';
import { IGenerateParameter } from '../../interface';
import { LeftHandleStyle, RightHandleStyle } from './handle-icon';
import NodeHeader from './node-header';

import { ITemplateNode } from '@/interfaces/database/flow';
import { memo } from 'react';
import styles from './index.less';

function InnerTemplateNode({
  id,
  data,
  isConnectable = true,
  selected,
}: NodeProps<ITemplateNode>) {
  const parameters: IGenerateParameter[] = get(data, 'form.parameters', []);
  const getLabel = useGetComponentLabelByValue(id);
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
        style={RightHandleStyle}
        id="b"
      ></Handle>

      <NodeHeader
        id={id}
        name={data.name}
        label={data.label}
        className={styles.nodeHeader}
      ></NodeHeader>

      <Flex gap={8} vertical className={styles.generateParameters}>
        {parameters.map((x) => (
          <Flex
            key={x.id}
            align="center"
            gap={6}
            className={styles.conditionBlock}
          >
            <label htmlFor="">{x.key}</label>
            <span className={styles.parameterValue}>
              {getLabel(x.component_id)}
            </span>
          </Flex>
        ))}
      </Flex>
    </section>
  );
}

export const TemplateNode = memo(InnerTemplateNode);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/template-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): TemplateNode
**Imports** (12): @/components/theme-provider, @xyflow/react, antd, classnames, lodash, ../../hooks/use-get-begin-query, ../../interface, ./handle-icon, ./node-header, @/interfaces/database/flow, react, ./index.less

## Detailed Component Breakdown

### Component/Function: `InnerTemplateNode`

### Component/Function: `TemplateNode`


## Dependencies & Imports

- `../../hooks/use-get-begin-query`
- `../../interface`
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

- Potential test files: `web/src/pages/agent/canvas/node/template-node.tsx`, `web/src/pages/agent/canvas/node/template-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [template-node.tsx_kw.md](./template-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.767436*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
