# Documentation: use-build-categorize-handle-positions.ts

**Path**: `web/src/pages/agent/canvas/node/use-build-categorize-handle-positions.ts`  
**Lines**: 49  
**Size**: 1189 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { useUpdateNodeInternals } from '@xyflow/react';
import { get } from 'lodash';
import { useEffect, useMemo } from 'react';
import { z } from 'zod';
import { useCreateCategorizeFormSchema } from '../../form/categorize-form/use-form-schema';

export const useBuildCategorizeHandlePositions = ({
  data,
  id,
}: {
  id: string;
  data: RAGFlowNodeType['data'];
}) => {
  const updateNodeInternals = useUpdateNodeInternals();

  const FormSchema = useCreateCategorizeFormSchema();

  type FormSchemaType = z.infer<typeof FormSchema>;

  const items: Required<FormSchemaType['items']> = useMemo(() => {
    return get(data, `form.items`, []);
  }, [data]);

  const positions = useMemo(() => {
    const list: Array<{
      top: number;
      name: string;
      uuid: string;
    }> &
      Required<FormSchemaType['items']> = [];

    items.forEach((x, idx) => {
      list.push({
        ...x,
        top: idx === 0 ? 86 : list[idx - 1].top + 8 + 24,
      });
    });

    return list;
  }, [items]);

  useEffect(() => {
    updateNodeInternals(id);
  }, [id, updateNodeInternals, items]);

  return { positions };
};

```

## Overview

**Imports** (6 total):
```typescript
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { useUpdateNodeInternals } from '@xyflow/react';
import { get } from 'lodash';
import { useEffect, useMemo } from 'react';
import { z } from 'zod';
import { useCreateCategorizeFormSchema } from '../../form/categorize-form/use-form-schema';
```

**Type Definitions** (1): FormSchemaType

**Functions/Constants** (6): useBuildCategorizeHandlePositions, updateNodeInternals, FormSchema, items, positions, list


## Detailed Component Walkthrough

### `useBuildCategorizeHandlePositions`
**Type**: Function/Component
**Parameters**: `{
  data,
  id,
}: {
  id: string;
  data: RAGFlowNodeType['data'];
}`


## Dependencies and Relationships

**External Dependencies** (5): @/interfaces/database/flow, @xyflow/react, lodash, react, zod
**Relative Imports** (1): ../../form/categorize-form/use-form-schema

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-build-categorize-handle-positions.ts`, `use-build-categorize-handle-positions_test.ts`