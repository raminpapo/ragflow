# Documentation: variable-aggregator-node.tsx

**Path**: `web/src/pages/agent/canvas/node/variable-aggregator-node.tsx`  
**Lines**: 37  
**Size**: 1328 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { NodeCollapsible } from '@/components/collapse';
import { BaseNode } from '@/interfaces/database/agent';
import { NodeProps } from '@xyflow/react';
import { RagNode } from '.';
import { VariableAggregatorFormSchemaType } from '../../form/variable-aggregator-form/schema';
import { useGetVariableLabelOrTypeByValue } from '../../hooks/use-get-begin-query';
import { LabelCard } from './card';

export function VariableAggregatorNode({
  ...props
}: NodeProps<BaseNode<VariableAggregatorFormSchemaType>>) {
  const { data } = props;
  const { getLabel } = useGetVariableLabelOrTypeByValue();

  return (
    <RagNode {...props}>
      <NodeCollapsible items={data.form?.groups}>
        {(x, idx) => (
          <section key={idx} className="space-y-1">
            <div className="flex justify-between items-center gap-2">
              <span className="flex-1 min-w-0 truncate"> {x.group_name}</span>
              <span className="text-text-secondary">{x.type}</span>
            </div>
            <div className="space-y-1">
              {x.variables?.map((y, index) => (
                <LabelCard key={index} className="truncate">
                  {getLabel(y.value)}
                </LabelCard>
              ))}
            </div>
          </section>
        )}
      </NodeCollapsible>
    </RagNode>
  );
}

```

## Overview

**Imports** (7 total):
```typescript
import { NodeCollapsible } from '@/components/collapse';
import { BaseNode } from '@/interfaces/database/agent';
import { NodeProps } from '@xyflow/react';
import { RagNode } from '.';
import { VariableAggregatorFormSchemaType } from '../../form/variable-aggregator-form/schema';
import { useGetVariableLabelOrTypeByValue } from '../../hooks/use-get-begin-query';
import { LabelCard } from './card';
```

**Functions/Constants** (1): VariableAggregatorNode


## Detailed Component Walkthrough

### `VariableAggregatorNode`
**Type**: Function/Component
**Parameters**: `{
  ...props
}: NodeProps<BaseNode<VariableAggregatorFormSchemaType>>`


## Dependencies and Relationships

**External Dependencies** (3): @/components/collapse, @/interfaces/database/agent, @xyflow/react
**Relative Imports** (4): ., ../../form/variable-aggregator-form/schema, ../../hooks/use-get-begin-query, ./card

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_variable-aggregator-node.tsx`, `variable-aggregator-node_test.tsx`