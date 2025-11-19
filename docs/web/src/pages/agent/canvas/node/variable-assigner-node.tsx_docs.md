# File Documentation: variable-assigner-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/variable-assigner-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,116 bytes (1.09 KB)
- **Lines**: 32
- **Words**: 102
- **Characters**: 1,116
- **Last Modified**: 2025-11-19T02:13:24.578586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/variable-assigner-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): VariableAssignerNode
**Imports** (7): @/components/collapse, @/interfaces/database/agent, @xyflow/react, ., ../../form/variable-assigner-form, ../../hooks/use-get-begin-query, ./card

## Detailed Component Breakdown

### Component/Function: `VariableAssignerNode`


## Dependencies & Imports

- `../../form/variable-assigner-form`
- `../../hooks/use-get-begin-query`
- `./card`
- `.`
- `@/components/collapse`
- `@/interfaces/database/agent`
- `@xyflow/react`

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

- Potential test files: `web/src/pages/agent/canvas/node/variable-assigner-node.tsx`, `web/src/pages/agent/canvas/node/variable-assigner-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [variable-assigner-node.tsx_kw.md](./variable-assigner-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.793520*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
