# Documentation: use-watch-change.ts

**Path**: `web/src/pages/agent/form/categorize-form/use-watch-change.ts`  
**Lines**: 18  
**Size**: 600 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../../store';

export function useWatchFormChange(id?: string, form?: UseFormReturn<any>) {
  let values = useWatch({ control: form?.control });
  const updateNodeForm = useGraphStore((state) => state.updateNodeForm);

  useEffect(() => {
    // Manually triggered form updates are synchronized to the canvas
    if (id) {
      values = form?.getValues();

      updateNodeForm(id, { ...values, items: values.items?.slice() || [] });
    }
  }, [id, updateNodeForm, values]);
}

```

## Overview

**Imports** (3 total):
```typescript
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../../store';
```

**Functions/Constants** (2): useWatchFormChange, updateNodeForm


## Detailed Component Walkthrough

### `useWatchFormChange`
**Type**: Function/Component
**Parameters**: `id?: string, form?: UseFormReturn<any>`


## Dependencies and Relationships

**External Dependencies** (2): react, react-hook-form
**Relative Imports** (1): ../../store

**Related Files in `web/src/pages/agent/form/categorize-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-watch-change.ts`, `use-watch-change_test.ts`