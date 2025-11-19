# Documentation: use-watch-change.ts

**Path**: `web/src/pages/agent/form/tavily-form/use-watch-change.ts`  
**Lines**: 24  
**Size**: 838 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../../store';
import { convertToStringArray } from '../../utils';

export function useWatchFormChange(id?: string, form?: UseFormReturn<any>) {
  let values = useWatch({ control: form?.control });
  const updateNodeForm = useGraphStore((state) => state.updateNodeForm);

  useEffect(() => {
    // Manually triggered form updates are synchronized to the canvas
    if (id) {
      values = form?.getValues();
      let nextValues: any = {
        ...values,
        include_domains: convertToStringArray(values.include_domains),
        exclude_domains: convertToStringArray(values.exclude_domains),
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
import { convertToStringArray } from '../../utils';
```

**Functions/Constants** (2): useWatchFormChange, updateNodeForm


## Detailed Component Walkthrough

### `useWatchFormChange`
**Type**: Function/Component
**Parameters**: `id?: string, form?: UseFormReturn<any>`


## Dependencies and Relationships

**External Dependencies** (2): react, react-hook-form
**Relative Imports** (2): ../../store, ../../utils

**Related Files in `web/src/pages/agent/form/tavily-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-watch-change.ts`, `use-watch-change_test.ts`