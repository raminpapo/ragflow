# Documentation: use-watch-form-change.ts

**Path**: `web/src/pages/agent/form/iteration-form/use-watch-form-change.ts`  
**Lines**: 31  
**Size**: 1016 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../../store';
import { OutputArray, OutputObject } from './interface';

export function transferToObject(list: OutputArray) {
  return list.reduce<OutputObject>((pre, cur) => {
    pre[cur.name] = { ref: cur.ref, type: cur.type };
    return pre;
  }, {});
}

export function useWatchFormChange(id?: string, form?: UseFormReturn) {
  let values = useWatch({ control: form?.control });
  const updateNodeForm = useGraphStore((state) => state.updateNodeForm);

  useEffect(() => {
    // Manually triggered form updates are synchronized to the canvas
    if (id && form?.formState.isDirty) {
      values = form?.getValues();
      console.log('🚀 ~ useEffect ~ values:', values);
      let nextValues: any = {
        ...values,
        outputs: transferToObject(values.outputs),
      };

      updateNodeForm(id, nextValues);
    }
  }, [form?.formState.isDirty, id, updateNodeForm, values]);
}

```

## Overview

**Imports** (4 total):
```typescript
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../../store';
import { OutputArray, OutputObject } from './interface';
```

**Functions/Constants** (3): transferToObject, useWatchFormChange, updateNodeForm


## Detailed Component Walkthrough

### `transferToObject`
**Type**: Function/Component
**Parameters**: `list: OutputArray`

### `useWatchFormChange`
**Type**: Function/Component
**Parameters**: `id?: string, form?: UseFormReturn`


## Dependencies and Relationships

**External Dependencies** (2): react, react-hook-form
**Relative Imports** (2): ../../store, ./interface

**Related Files in `web/src/pages/agent/form/iteration-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-watch-form-change.ts`, `use-watch-form-change_test.ts`