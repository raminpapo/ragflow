# File Documentation: file-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/file-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,108 bytes (2.06 KB)
- **Lines**: 63
- **Words**: 213
- **Characters**: 2,108
- **Last Modified**: 2025-11-19T02:13:24.568586
- **Extension**: `.tsx`

## Original Source

```tsx
import { IBeginNode } from '@/interfaces/database/flow';
import { cn } from '@/lib/utils';
import { NodeProps, Position } from '@xyflow/react';
import get from 'lodash/get';
import { memo } from 'react';
import { useTranslation } from 'react-i18next';
import {
  BeginQueryType,
  BeginQueryTypeIconMap,
  NodeHandleId,
  Operator,
} from '../../constant';
import { BeginQuery } from '../../interface';
import OperatorIcon from '../../operator-icon';
import { CommonHandle } from './handle';
import { RightHandleStyle } from './handle-icon';
import styles from './index.less';
import { NodeWrapper } from './node-wrapper';

// TODO: do not allow other nodes to connect to this node
function InnerFileNode({ data, id, selected }: NodeProps<IBeginNode>) {
  const { t } = useTranslation();
  const inputs: Record<string, BeginQuery> = get(data, 'form.inputs', {});

  return (
    <NodeWrapper selected={selected}>
      <CommonHandle
        type="source"
        position={Position.Right}
        isConnectable
        style={RightHandleStyle}
        nodeId={id}
        id={NodeHandleId.Start}
      ></CommonHandle>

      <section className="flex items-center  gap-2">
        <OperatorIcon name={data.label as Operator}></OperatorIcon>
        <div className="truncate text-center font-semibold text-sm">
          {t(`flow.begin`)}
        </div>
      </section>
      <section className={cn(styles.generateParameters, 'flex gap-2 flex-col')}>
        {Object.entries(inputs).map(([key, val], idx) => {
          const Icon = BeginQueryTypeIconMap[val.type as BeginQueryType];
          return (
            <div
              key={idx}
              className={cn(styles.conditionBlock, 'flex gap-1.5 items-center')}
            >
              <Icon className="size-4" />
              <label htmlFor="">{key}</label>
              <span className={styles.parameterValue}>{val.name}</span>
              <span className="flex-1">{val.optional ? 'Yes' : 'No'}</span>
            </div>
          );
        })}
      </section>
    </NodeWrapper>
  );
}

export const FileNode = memo(InnerFileNode);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/file-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): FileNode
**Imports** (12): @/interfaces/database/flow, @/lib/utils, @xyflow/react, lodash/get, react, react-i18next, ../../interface, ../../operator-icon, ./handle, ./handle-icon, ./index.less, ./node-wrapper

## Detailed Component Breakdown

### Component/Function: `InnerFileNode`

### Component/Function: `Icon`

### Component/Function: `FileNode`


## Dependencies & Imports

- `../../interface`
- `../../operator-icon`
- `./handle-icon`
- `./handle`
- `./index.less`
- `./node-wrapper`
- `@/interfaces/database/flow`
- `@/lib/utils`
- `@xyflow/react`
- `lodash/get`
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

📝 **Note**: Contains TODO/FIXME comments indicating pending work.

## Related Files

- Potential test files: `web/src/pages/agent/canvas/node/file-node.tsx`, `web/src/pages/agent/canvas/node/file-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [file-node.tsx_kw.md](./file-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.680547*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
