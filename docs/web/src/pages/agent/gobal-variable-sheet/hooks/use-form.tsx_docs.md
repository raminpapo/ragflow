# Documentation: use-form.tsx

**Path**: `web/src/pages/agent/gobal-variable-sheet/hooks/use-form.tsx`  
**Lines**: 45  
**Size**: 1300 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useFetchAgent } from '@/hooks/use-agent-request';
import { GlobalVariableType } from '@/interfaces/database/agent';
import { useCallback } from 'react';
import { FieldValues } from 'react-hook-form';
import { useSaveGraph } from '../../hooks/use-save-graph';
import { TypesWithArray } from '../constant';

export const useHandleForm = () => {
  const { data, refetch } = useFetchAgent();
  const { saveGraph, loading } = useSaveGraph();
  const handleObjectData = (value: any) => {
    try {
      return JSON.parse(value);
    } catch (error) {
      return value;
    }
  };
  const handleSubmit = useCallback(
    async (fieldValue: FieldValues) => {
      const param = {
        ...(data.dsl?.variables || {}),
        [fieldValue.name]: {
          ...fieldValue,
          value:
            fieldValue.type === TypesWithArray.Object ||
            fieldValue.type === TypesWithArray.ArrayObject
              ? handleObjectData(fieldValue.value)
              : fieldValue.value,
        },
      } as Record<string, GlobalVariableType>;

      const res = await saveGraph(undefined, {
        globalVariables: param,
      });

      if (res.code === 0) {
        refetch();
      }
    },
    [data.dsl?.variables, refetch, saveGraph],
  );

  return { handleSubmit, loading };
};

```

## Overview

**Imports** (6 total):
```typescript
import { useFetchAgent } from '@/hooks/use-agent-request';
import { GlobalVariableType } from '@/interfaces/database/agent';
import { useCallback } from 'react';
import { FieldValues } from 'react-hook-form';
import { useSaveGraph } from '../../hooks/use-save-graph';
import { TypesWithArray } from '../constant';
```

**Functions/Constants** (5): useHandleForm, handleObjectData, handleSubmit, param, res


## Detailed Component Walkthrough

### `useHandleForm`
**Type**: Function/Component

### `handleObjectData`
**Type**: Function/Component
**Parameters**: `value: any`


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/use-agent-request, @/interfaces/database/agent, react, react-hook-form
**Relative Imports** (2): ../../hooks/use-save-graph, ../constant

**Related Files in `web/src/pages/agent/gobal-variable-sheet/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-form.tsx`, `use-form_test.tsx`