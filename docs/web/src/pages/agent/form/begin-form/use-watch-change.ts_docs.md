# File Documentation: use-watch-change.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/begin-form/use-watch-change.ts`
- **Type**: TypeScript Source Code
- **Size**: 930 bytes (0.91 KB)
- **Lines**: 32
- **Words**: 87
- **Characters**: 930
- **Last Modified**: 2025-11-19T02:13:24.594586
- **Extension**: `.ts`

## Original Source

```typescript
import { omit } from 'lodash';
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import { BeginQuery } from '../../interface';
import useGraphStore from '../../store';

export function transferInputsArrayToObject(inputs: BeginQuery[] = []) {
  return inputs.reduce<Record<string, Omit<BeginQuery, 'key'>>>((pre, cur) => {
    pre[cur.key] = omit(cur, 'key');

    return pre;
  }, {});
}

export function useWatchFormChange(id?: string, form?: UseFormReturn) {
  let values = useWatch({ control: form?.control });
  const updateNodeForm = useGraphStore((state) => state.updateNodeForm);

  useEffect(() => {
    if (id) {
      values = form?.getValues() || {};

      const nextValues = {
        ...values,
        inputs: transferInputsArrayToObject(values.inputs),
      };

      updateNodeForm(id, nextValues);
    }
  }, [form?.formState.isDirty, id, updateNodeForm, values]);
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/begin-form/use-watch-change.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): transferInputsArrayToObject, useWatchFormChange
**Imports** (5): lodash, react, react-hook-form, ../../interface, ../../store

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../interface`
- `../../store`
- `lodash`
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

- Potential test files: `web/src/pages/agent/form/begin-form/use-watch-change.ts`, `web/src/pages/agent/form/begin-form/use-watch-change.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [use-watch-change.ts_kw.md](./use-watch-change.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.950832*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
