# Documentation: keyword-node.tsx

**Path**: `web/src/pages/agent/canvas/node/keyword-node.tsx`  
**Lines**: 59  
**Size**: 1507 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (10 total):
```typescript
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
```

**Functions/Constants** (2): InnerKeywordNode, KeywordNode


## Detailed Component Walkthrough

### `InnerKeywordNode`
**Type**: Function/Component
**Parameters**: `{
  id,
  data,
  isConnectable = true,
  selected,
}: NodeProps<IKeywordNode>`


## Dependencies and Relationships

**External Dependencies** (6): @/components/theme-provider, @/interfaces/database/flow, @xyflow/react, classnames, lodash, react
**Relative Imports** (4): ./card, ./handle-icon, ./index.less, ./node-header

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_keyword-node.tsx`, `keyword-node_test.tsx`