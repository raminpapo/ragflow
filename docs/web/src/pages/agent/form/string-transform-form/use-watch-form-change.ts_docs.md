# File Documentation: use-watch-form-change.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/string-transform-form/use-watch-form-change.ts`
- **Type**: TypeScript Source Code
- **Size**: 885 bytes (0.86 KB)
- **Lines**: 27
- **Words**: 82
- **Characters**: 885
- **Last Modified**: 2025-11-19T02:13:24.633586
- **Extension**: `.ts`

## Original Source

```typescript
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import { StringTransformMethod } from '../../constant';
import useGraphStore from '../../store';

export function useWatchFormChange(id?: string, form?: UseFormReturn<any>) {
  let values = useWatch({ control: form?.control });
  const updateNodeForm = useGraphStore((state) => state.updateNodeForm);

  useEffect(() => {
    // Manually triggered form updates are synchronized to the canvas
    if (id && form?.formState.isDirty) {
      values = form?.getValues();
      let nextValues: any = values;

      if (
        values.delimiters !== undefined &&
        values.method === StringTransformMethod.Merge
      ) {
        nextValues.delimiters = [values.delimiters];
      }

      updateNodeForm(id, nextValues);
    }
  }, [form?.formState.isDirty, id, updateNodeForm, values]);
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/string-transform-form/use-watch-form-change.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useWatchFormChange
**Imports** (4): react, react-hook-form, ../../constant, ../../store

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../constant`
- `../../store`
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

- Potential test files: `web/src/pages/agent/form/string-transform-form/use-watch-form-change.ts`, `web/src/pages/agent/form/string-transform-form/use-watch-form-change.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [use-watch-form-change.ts_kw.md](./use-watch-form-change.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.284739*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
