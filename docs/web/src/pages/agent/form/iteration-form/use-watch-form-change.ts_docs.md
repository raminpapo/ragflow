# File Documentation: use-watch-form-change.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/iteration-form/use-watch-form-change.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,019 bytes (1.00 KB)
- **Lines**: 31
- **Words**: 101
- **Characters**: 1,016
- **Last Modified**: 2025-11-19T02:13:24.619586
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/iteration-form/use-watch-form-change.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): transferToObject, useWatchFormChange
**Imports** (4): react, react-hook-form, ../../store, ./interface

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../store`
- `./interface`
- `react-hook-form`
- `react`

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

- Potential test files: `web/src/pages/agent/form/iteration-form/use-watch-form-change.ts`, `web/src/pages/agent/form/iteration-form/use-watch-form-change.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [use-watch-form-change.ts_kw.md](./use-watch-form-change.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.186481*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
