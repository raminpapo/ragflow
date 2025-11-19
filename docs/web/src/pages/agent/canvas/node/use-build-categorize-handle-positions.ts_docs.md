# File Documentation: use-build-categorize-handle-positions.ts

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/use-build-categorize-handle-positions.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,189 bytes (1.16 KB)
- **Lines**: 49
- **Words**: 110
- **Characters**: 1,189
- **Last Modified**: 2025-11-19T02:13:24.577586
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/canvas/node/use-build-categorize-handle-positions.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useBuildCategorizeHandlePositions
**Imports** (6): @/interfaces/database/flow, @xyflow/react, lodash, react, zod, ../../form/categorize-form/use-form-schema

## Detailed Component Breakdown

### Component/Function: `FormSchema`


## Dependencies & Imports

- `../../form/categorize-form/use-form-schema`
- `@/interfaces/database/flow`
- `@xyflow/react`
- `lodash`
- `react`
- `zod`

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

- Potential test files: `web/src/pages/agent/canvas/node/use-build-categorize-handle-positions.ts`, `web/src/pages/agent/canvas/node/use-build-categorize-handle-positions.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [use-build-categorize-handle-positions.ts_kw.md](./use-build-categorize-handle-positions.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.781653*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
