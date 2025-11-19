# Documentation: use-watch-change.ts

**Path**: `web/src/pages/agent/form/switch-form/use-watch-change.ts`  
**Lines**: 25  
**Size**: 967 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { ISwitchCondition } from '@/interfaces/database/agent';
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../../store';

export function useWatchFormChange(id?: string, form?: UseFormReturn) {
  let values = useWatch({ control: form?.control });
  const updateNodeForm = useGraphStore((state) => state.updateNodeForm);

  useEffect(() => {
    // Manually triggered form updates are synchronized to the canvas
    console.log('🚀 ~ useWatchFormChange ~ values:', form?.formState.isDirty);
    if (id) {
      values = form?.getValues() || {};
      let nextValues: any = {
        ...values,
        conditions:
          values?.conditions?.map((x: ISwitchCondition) => ({ ...x })) ?? [], // Changing the form value with useFieldArray does not change the array reference
      };

      updateNodeForm(id, nextValues);
    }
  }, [form?.formState.isDirty, id, updateNodeForm, values]);
}

```

## Overview

**Imports** (4 total):
```typescript
import { ISwitchCondition } from '@/interfaces/database/agent';
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../../store';
```

**Functions/Constants** (2): useWatchFormChange, updateNodeForm


## Detailed Component Walkthrough

### `useWatchFormChange`
**Type**: Function/Component
**Parameters**: `id?: string, form?: UseFormReturn`


## Dependencies and Relationships

**External Dependencies** (3): @/interfaces/database/agent, react, react-hook-form
**Relative Imports** (1): ../../store

**Related Files in `web/src/pages/agent/form/switch-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-watch-change.ts`, `use-watch-change_test.ts`