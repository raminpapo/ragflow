# Documentation: list-operations-node.tsx

**Path**: `web/src/pages/agent/canvas/node/list-operations-node.tsx`  
**Lines**: 23  
**Size**: 667 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (7 total):
```typescript
import { BaseNode } from '@/interfaces/database/agent';
import { NodeProps } from '@xyflow/react';
import { camelCase } from 'lodash';
import { useTranslation } from 'react-i18next';
import { RagNode } from '.';
import { ListOperationsFormSchemaType } from '../../form/list-operations-form';
import { LabelCard } from './card';
```

**Functions/Constants** (1): ListOperationsNode


## Detailed Component Walkthrough

### `ListOperationsNode`
**Type**: Function/Component
**Parameters**: `{
  ...props
}: NodeProps<BaseNode<ListOperationsFormSchemaType>>`


## Dependencies and Relationships

**External Dependencies** (4): @/interfaces/database/agent, @xyflow/react, lodash, react-i18next
**Relative Imports** (3): ., ../../form/list-operations-form, ./card

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_list-operations-node.tsx`, `list-operations-node_test.tsx`