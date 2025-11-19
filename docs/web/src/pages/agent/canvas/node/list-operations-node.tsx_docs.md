# File Documentation: list-operations-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/list-operations-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 667 bytes (0.65 KB)
- **Lines**: 23
- **Words**: 60
- **Characters**: 667
- **Last Modified**: 2025-11-19T02:13:24.570586
- **Extension**: `.tsx`

## Original Source

```tsx
import { BaseNode } from '@/interfaces/database/agent';
import { NodeProps } from '@xyflow/react';
import { camelCase } from 'lodash';
import { useTranslation } from 'react-i18next';
import { RagNode } from '.';
import { ListOperationsFormSchemaType } from '../../form/list-operations-form';
import { LabelCard } from './card';

export function ListOperationsNode({
  ...props
}: NodeProps<BaseNode<ListOperationsFormSchemaType>>) {
  const { data } = props;
  const { t } = useTranslation();

  return (
    <RagNode {...props}>
      <LabelCard>
        {t(`flow.ListOperationsOptions.${camelCase(data.form?.operations)}`)}
      </LabelCard>
    </RagNode>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/list-operations-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ListOperationsNode
**Imports** (7): @/interfaces/database/agent, @xyflow/react, lodash, react-i18next, ., ../../form/list-operations-form, ./card

## Detailed Component Breakdown

### Component/Function: `ListOperationsNode`


## Dependencies & Imports

- `../../form/list-operations-form`
- `./card`
- `.`
- `@/interfaces/database/agent`
- `@xyflow/react`
- `lodash`
- `react-i18next`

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

- Potential test files: `web/src/pages/agent/canvas/node/list-operations-node.tsx`, `web/src/pages/agent/canvas/node/list-operations-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [list-operations-node.tsx_kw.md](./list-operations-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.710241*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
