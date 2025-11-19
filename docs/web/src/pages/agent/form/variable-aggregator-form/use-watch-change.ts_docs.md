# File Documentation: use-watch-change.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/variable-aggregator-form/use-watch-change.ts`
- **Type**: TypeScript Source Code
- **Size**: 913 bytes (0.89 KB)
- **Lines**: 32
- **Words**: 79
- **Characters**: 913
- **Last Modified**: 2025-11-19T02:13:24.653587
- **Extension**: `.ts`

## Original Source

```typescript
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../../store';
import { VariableAggregatorFormSchemaType } from './schema';

export function useWatchFormChange(
  id?: string,
  form?: UseFormReturn<VariableAggregatorFormSchemaType>,
) {
  let values = useWatch({ control: form?.control });
  const { replaceNodeForm } = useGraphStore((state) => state);

  useEffect(() => {
    if (id && form?.formState.isDirty) {
      const outputs = values.groups?.reduce(
        (pre, cur) => {
          if (cur.group_name) {
            pre[cur.group_name] = {
              type: cur.type,
            };
          }

          return pre;
        },
        {} as Record<string, Record<string, any>>,
      );

      replaceNodeForm(id, { ...values, outputs: outputs ?? {} });
    }
  }, [form?.formState.isDirty, id, replaceNodeForm, values]);
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/variable-aggregator-form/use-watch-change.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useWatchFormChange
**Imports** (4): react, react-hook-form, ../../store, ./schema

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../store`
- `./schema`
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

- Potential test files: `web/src/pages/agent/form/variable-aggregator-form/use-watch-change.ts`, `web/src/pages/agent/form/variable-aggregator-form/use-watch-change.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [use-watch-change.ts_kw.md](./use-watch-change.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.445951*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
