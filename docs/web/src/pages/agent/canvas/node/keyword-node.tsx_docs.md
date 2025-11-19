# File Documentation: keyword-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/keyword-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,507 bytes (1.47 KB)
- **Lines**: 59
- **Words**: 135
- **Characters**: 1,507
- **Last Modified**: 2025-11-19T02:13:24.570586
- **Extension**: `.tsx`

## Original Source

```tsx
import { useTheme } from '@/components/theme-provider';
import { IKeywordNode } from '@/interfaces/database/flow';
import { Handle, NodeProps, Position } from '@xyflow/react';
import classNames from 'classnames';
import { get } from 'lodash';
import { memo } from 'react';
import { LLMLabelCard } from './card';
import { LeftHandleStyle, RightHandleStyle } from './handle-icon';
import styles from './index.less';
import NodeHeader from './node-header';

export function InnerKeywordNode({
  id,
  data,
  isConnectable = true,
  selected,
}: NodeProps<IKeywordNode>) {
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

      <LLMLabelCard llmId={get(data, 'form.llm_id')}></LLMLabelCard>
    </section>
  );
}

export const KeywordNode = memo(InnerKeywordNode);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/keyword-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): InnerKeywordNode, KeywordNode
**Imports** (10): @/components/theme-provider, @/interfaces/database/flow, @xyflow/react, classnames, lodash, react, ./card, ./handle-icon, ./index.less, ./node-header

## Detailed Component Breakdown

### Component/Function: `InnerKeywordNode`

### Component/Function: `KeywordNode`


## Dependencies & Imports

- `./card`
- `./handle-icon`
- `./index.less`
- `./node-header`
- `@/components/theme-provider`
- `@/interfaces/database/flow`
- `@xyflow/react`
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

- Potential test files: `web/src/pages/agent/canvas/node/keyword-node.tsx`, `web/src/pages/agent/canvas/node/keyword-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [keyword-node.tsx_kw.md](./keyword-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.706901*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
