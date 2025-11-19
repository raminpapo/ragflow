# Documentation: variable-assigner-node.tsx

**Path**: `web/src/pages/agent/canvas/node/variable-assigner-node.tsx`  
**Lines**: 32  
**Size**: 1116 bytes  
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
import { VariableAssignerFormSchemaType } from '../../form/variable-assigner-form';
import { useGetVariableLabelOrTypeByValue } from '../../hooks/use-get-begin-query';
import { LabelCard } from './card';

export function VariableAssignerNode({
  ...props
}: NodeProps<BaseNode<VariableAssignerFormSchemaType>>) {
  const { data } = props;
  const { getLabel } = useGetVariableLabelOrTypeByValue();

  return (
    <RagNode {...props}>
      <NodeCollapsible items={data.form?.variables}>
        {(x, idx) => (
          <section key={idx} className="space-y-1">
            <LabelCard key={idx} className="flex justify-between gap-2">
              <span className="flex truncate min-w-0">
                {getLabel(x.variable)}
              </span>
              <span className="border px-1 rounded-sm">{x.operator}</span>
            </LabelCard>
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
import { VariableAssignerFormSchemaType } from '../../form/variable-assigner-form';
import { useGetVariableLabelOrTypeByValue } from '../../hooks/use-get-begin-query';
import { LabelCard } from './card';
```

**Functions/Constants** (1): VariableAssignerNode


## Detailed Component Walkthrough

### `VariableAssignerNode`
**Type**: Function/Component
**Parameters**: `{
  ...props
}: NodeProps<BaseNode<VariableAssignerFormSchemaType>>`


## Dependencies and Relationships

**External Dependencies** (3): @/components/collapse, @/interfaces/database/agent, @xyflow/react
**Relative Imports** (4): ., ../../form/variable-assigner-form, ../../hooks/use-get-begin-query, ./card

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_variable-assigner-node.tsx`, `variable-assigner-node_test.tsx`