# File Documentation: use-watch-form-change.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-watch-form-change.ts`
- **Type**: TypeScript Source Code
- **Size**: 707 bytes (0.69 KB)
- **Lines**: 23
- **Words**: 67
- **Characters**: 707
- **Last Modified**: 2025-11-19T02:13:24.668587
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-watch-form-change.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useWatchFormChange
**Imports** (3): react, react-hook-form, ../store

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../store`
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

- Potential test files: `web/src/pages/agent/hooks/use-watch-form-change.ts`, `web/src/pages/agent/hooks/use-watch-form-change.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [use-watch-form-change.ts_kw.md](./use-watch-form-change.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.630908*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
