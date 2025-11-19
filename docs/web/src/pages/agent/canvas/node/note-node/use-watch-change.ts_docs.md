# File Documentation: use-watch-change.ts

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/note-node/use-watch-change.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,007 bytes (0.98 KB)
- **Lines**: 31
- **Words**: 101
- **Characters**: 1,007
- **Last Modified**: 2025-11-19T02:13:24.572586
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/canvas/node/note-node/use-watch-change.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): useWatchFormChange, useWatchNameFormChange
**Imports** (3): @/pages/agent/store, react, react-hook-form

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/pages/agent/store`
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

- Potential test files: `web/src/pages/agent/canvas/node/note-node/use-watch-change.ts`, `web/src/pages/agent/canvas/node/note-node/use-watch-change.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [use-watch-change.ts_kw.md](./use-watch-change.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.727398*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
