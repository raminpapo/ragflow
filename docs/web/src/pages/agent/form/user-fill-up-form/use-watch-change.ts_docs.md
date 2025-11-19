# File Documentation: use-watch-change.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/user-fill-up-form/use-watch-change.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,034 bytes (1.01 KB)
- **Lines**: 36
- **Words**: 100
- **Characters**: 1,034
- **Last Modified**: 2025-11-19T02:13:24.651587
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/user-fill-up-form/use-watch-change.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): useWatchFormChange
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

📝 **Note**: Contains TODO/FIXME comments indicating pending work.

## Related Files

- Potential test files: `web/src/pages/agent/form/user-fill-up-form/use-watch-change.ts`, `web/src/pages/agent/form/user-fill-up-form/use-watch-change.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [use-watch-change.ts_kw.md](./use-watch-change.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.422875*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
