# Documentation: use-watch-change.ts

**Path**: `web/src/pages/agent/canvas/node/note-node/use-watch-change.ts`  
**Lines**: 31  
**Size**: 1007 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import useGraphStore from '@/pages/agent/store';
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';

export function useWatchFormChange(id?: string, form?: UseFormReturn<any>) {
  let values = useWatch({ control: form?.control });
  const updateNodeForm = useGraphStore((state) => state.updateNodeForm);

  useEffect(() => {
    // Manually triggered form updates are synchronized to the canvas
    if (id) {
      values = form?.getValues() || {};
      let nextValues: any = values;

      updateNodeForm(id, nextValues);
    }
  }, [id, updateNodeForm, values]);
}

export function useWatchNameFormChange(id?: string, form?: UseFormReturn<any>) {
  let values = useWatch({ control: form?.control });
  const updateNodeName = useGraphStore((state) => state.updateNodeName);

  useEffect(() => {
    // Manually triggered form updates are synchronized to the canvas
    if (id) {
      updateNodeName(id, values.name);
    }
  }, [id, updateNodeName, values]);
}

```

## Overview

**Imports** (3 total):
```typescript
import useGraphStore from '@/pages/agent/store';
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
```

**Functions/Constants** (4): useWatchFormChange, updateNodeForm, useWatchNameFormChange, updateNodeName


## Detailed Component Walkthrough

### `useWatchFormChange`
**Type**: Function/Component
**Parameters**: `id?: string, form?: UseFormReturn<any>`

### `useWatchNameFormChange`
**Type**: Function/Component
**Parameters**: `id?: string, form?: UseFormReturn<any>`


## Dependencies and Relationships

**External Dependencies** (3): @/pages/agent/store, react, react-hook-form

**Related Files in `web/src/pages/agent/canvas/node/note-node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-watch-change.ts`, `use-watch-change_test.ts`