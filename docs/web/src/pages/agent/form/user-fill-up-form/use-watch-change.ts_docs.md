# Documentation: use-watch-change.ts

**Path**: `web/src/pages/agent/form/user-fill-up-form/use-watch-change.ts`  
**Lines**: 36  
**Size**: 1034 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { omit } from 'lodash';
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import { BeginQuery } from '../../interface';
import useGraphStore from '../../store';

function transferInputsArrayToObject(inputs: BeginQuery[] = []) {
  return inputs.reduce<Record<string, Omit<BeginQuery, 'key'>>>((pre, cur) => {
    pre[cur.key] = omit(cur, 'key');

    return pre;
  }, {});
}

export function useWatchFormChange(id?: string, form?: UseFormReturn) {
  let values = useWatch({ control: form?.control });
  const updateNodeForm = useGraphStore((state) => state.updateNodeForm);

  useEffect(() => {
    // TODO: This should only be executed when the form changes
    if (id) {
      values = form?.getValues() || {};

      const inputs = transferInputsArrayToObject(values.inputs);

      const nextValues = {
        ...values,
        inputs,
        outputs: inputs,
      };

      updateNodeForm(id, nextValues);
    }
  }, [form?.formState.isDirty, id, updateNodeForm, values]);
}

```

## Overview

**Imports** (5 total):
```typescript
import { omit } from 'lodash';
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import { BeginQuery } from '../../interface';
import useGraphStore from '../../store';
```

**Functions/Constants** (5): transferInputsArrayToObject, useWatchFormChange, updateNodeForm, inputs, nextValues


## Detailed Component Walkthrough

### `transferInputsArrayToObject`
**Type**: Function/Component
**Parameters**: `inputs: BeginQuery[] = []`

### `useWatchFormChange`
**Type**: Function/Component
**Parameters**: `id?: string, form?: UseFormReturn`


## Dependencies and Relationships

**External Dependencies** (3): lodash, react, react-hook-form
**Relative Imports** (2): ../../interface, ../../store

**Related Files in `web/src/pages/agent/form/user-fill-up-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-watch-change.ts`, `use-watch-change_test.ts`