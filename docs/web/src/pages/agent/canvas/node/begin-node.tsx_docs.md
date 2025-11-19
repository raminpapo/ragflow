# Documentation: begin-node.tsx

**Path**: `web/src/pages/agent/canvas/node/begin-node.tsx`  
**Lines**: 65  
**Size**: 2219 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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
import { LabelCard } from './card';
import { CommonHandle } from './handle';
import { RightHandleStyle } from './handle-icon';
import styles from './index.less';
import { NodeWrapper } from './node-wrapper';

// TODO: do not allow other nodes to connect to this node
function InnerBeginNode({ data, id, selected }: NodeProps<IBeginNode>) {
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
            <LabelCard key={idx} className={cn('flex gap-1.5 items-center')}>
              <Icon className="size-3.5" />
              <label htmlFor="" className="text-accent-primary text-sm italic">
                {key}
              </label>
              <LabelCard className="py-0.5 truncate flex-1">
                {val.name}
              </LabelCard>
              <span className="flex-1">{val.optional ? 'Yes' : 'No'}</span>
            </LabelCard>
          );
        })}
      </section>
    </NodeWrapper>
  );
}

export const BeginNode = memo(InnerBeginNode);

```

## Overview

**Imports** (14 total):
```typescript
import { IBeginNode } from '@/interfaces/database/flow';
import { cn } from '@/lib/utils';
import { NodeProps, Position } from '@xyflow/react';
import get from 'lodash/get';
import { memo } from 'react';
import { useTranslation } from 'react-i18next';
import {
import { BeginQuery } from '../../interface';
import OperatorIcon from '../../operator-icon';
import { LabelCard } from './card';
import { CommonHandle } from './handle';
import { RightHandleStyle } from './handle-icon';
import styles from './index.less';
import { NodeWrapper } from './node-wrapper';
```

**Type Definitions** (1): as

**Functions/Constants** (4): InnerBeginNode, inputs, Icon, BeginNode


## Detailed Component Walkthrough

### `InnerBeginNode`
**Type**: Function/Component
**Parameters**: `{ data, id, selected }: NodeProps<IBeginNode>`


## Dependencies and Relationships

**External Dependencies** (6): @/interfaces/database/flow, @/lib/utils, @xyflow/react, lodash/get, react, react-i18next
**Relative Imports** (7): ../../interface, ../../operator-icon, ./card, ./handle, ./handle-icon, ./index.less, ./node-wrapper

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_begin-node.tsx`, `begin-node_test.tsx`