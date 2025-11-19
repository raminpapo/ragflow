# File Documentation: use-watch-change.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/switch-form/use-watch-change.ts`
- **Type**: TypeScript Source Code
- **Size**: 970 bytes (0.95 KB)
- **Lines**: 25
- **Words**: 94
- **Characters**: 967
- **Last Modified**: 2025-11-19T02:13:24.634586
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/switch-form/use-watch-change.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useWatchFormChange
**Imports** (4): @/interfaces/database/agent, react, react-hook-form, ../../store

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../store`
- `@/interfaces/database/agent`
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

- Potential test files: `web/src/pages/agent/form/switch-form/use-watch-change.ts`, `web/src/pages/agent/form/switch-form/use-watch-change.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [use-watch-change.ts_kw.md](./use-watch-change.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.296141*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
