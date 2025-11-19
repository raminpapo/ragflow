# File Documentation: retrieval-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/retrieval-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,454 bytes (2.40 KB)
- **Lines**: 74
- **Words**: 213
- **Characters**: 2,454
- **Last Modified**: 2025-11-19T02:13:24.574586
- **Extension**: `.tsx`

## Original Source

```tsx
import { NodeCollapsible } from '@/components/collapse';
import { RAGFlowAvatar } from '@/components/ragflow-avatar';
import { useFetchKnowledgeList } from '@/hooks/knowledge-hooks';
import { IRetrievalNode } from '@/interfaces/database/flow';
import { NodeProps, Position } from '@xyflow/react';
import classNames from 'classnames';
import { get } from 'lodash';
import { memo } from 'react';
import { NodeHandleId } from '../../constant';
import { useGetVariableLabelOrTypeByValue } from '../../hooks/use-get-begin-query';
import { CommonHandle, LeftEndHandle } from './handle';
import styles from './index.less';
import NodeHeader from './node-header';
import { NodeWrapper } from './node-wrapper';
import { ToolBar } from './toolbar';

function InnerRetrievalNode({
  id,
  data,
  isConnectable = true,
  selected,
}: NodeProps<IRetrievalNode>) {
  const knowledgeBaseIds: string[] = get(data, 'form.kb_ids', []);
  const { list: knowledgeList } = useFetchKnowledgeList(true);

  const { getLabel } = useGetVariableLabelOrTypeByValue(id);

  return (
    <ToolBar selected={selected} id={id} label={data.label}>
      <NodeWrapper selected={selected}>
        <LeftEndHandle></LeftEndHandle>
        <CommonHandle
          id={NodeHandleId.Start}
          type="source"
          position={Position.Right}
          isConnectable={isConnectable}
          nodeId={id}
          isConnectableEnd={false}
        ></CommonHandle>
        <NodeHeader
          id={id}
          name={data.name}
          label={data.label}
          className={classNames({
            [styles.nodeHeader]: knowledgeBaseIds.length > 0,
          })}
        ></NodeHeader>
        <NodeCollapsible items={knowledgeBaseIds}>
          {(id) => {
            const item = knowledgeList.find((y) => id === y.id);
            const label = getLabel(id);

            return (
              <div className={styles.nodeText} key={id}>
                <div className="flex items-center gap-1.5">
                  <RAGFlowAvatar
                    className="size-6 rounded-lg"
                    avatar={item?.avatar}
                    name={item ? item?.name : id}
                  />

                  <div className={'truncate flex-1'}>{label || item?.name}</div>
                </div>
              </div>
            );
          }}
        </NodeCollapsible>
      </NodeWrapper>
    </ToolBar>
  );
}

export const RetrievalNode = memo(InnerRetrievalNode);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/retrieval-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): RetrievalNode
**Imports** (15): @/components/collapse, @/components/ragflow-avatar, @/hooks/knowledge-hooks, @/interfaces/database/flow, @xyflow/react, classnames, lodash, react, ../../constant, ../../hooks/use-get-begin-query, ./handle, ./index.less, ./node-header, ./node-wrapper, ./toolbar

## Detailed Component Breakdown

### Component/Function: `InnerRetrievalNode`

### Component/Function: `RetrievalNode`


## Dependencies & Imports

- `../../constant`
- `../../hooks/use-get-begin-query`
- `./handle`
- `./index.less`
- `./node-header`
- `./node-wrapper`
- `./toolbar`
- `@/components/collapse`
- `@/components/ragflow-avatar`
- `@/hooks/knowledge-hooks`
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

- Potential test files: `web/src/pages/agent/canvas/node/retrieval-node.tsx`, `web/src/pages/agent/canvas/node/retrieval-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [retrieval-node.tsx_kw.md](./retrieval-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.752417*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
