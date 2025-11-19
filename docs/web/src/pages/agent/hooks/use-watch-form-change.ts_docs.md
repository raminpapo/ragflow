# Documentation: use-watch-form-change.ts

**Path**: `web/src/pages/agent/hooks/use-watch-form-change.ts`  
**Lines**: 23  
**Size**: 707 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../store';

export function useWatchFormChange(
  id?: string,
  form?: UseFormReturn<any>,
  enableReplacement = false,
) {
  let values = useWatch({ control: form?.control });
  const { updateNodeForm, replaceNodeForm } = useGraphStore((state) => state);

  useEffect(() => {
    // Manually triggered form updates are synchronized to the canvas
    if (id) {
      values = form?.getValues() || {};
      let nextValues: any = values;

      (enableReplacement ? replaceNodeForm : updateNodeForm)(id, nextValues);
    }
  }, [form?.formState.isDirty, id, updateNodeForm, values]);
}

```

## Overview

**Imports** (3 total):
```typescript
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../store';
```

**Functions/Constants** (1): useWatchFormChange


## Detailed Component Walkthrough

### `useWatchFormChange`
**Type**: Function/Component
**Parameters**: `
  id?: string,
  form?: UseFormReturn<any>,
  enableReplacement = false,
`


## Dependencies and Relationships

**External Dependencies** (2): react, react-hook-form
**Relative Imports** (1): ../store

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-watch-form-change.ts`, `use-watch-form-change_test.ts`