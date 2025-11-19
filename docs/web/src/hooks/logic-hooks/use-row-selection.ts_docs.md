# File Documentation: use-row-selection.ts

## File Metadata
- **Path**: `web/src/hooks/logic-hooks/use-row-selection.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,037 bytes (1.01 KB)
- **Lines**: 40
- **Words**: 90
- **Characters**: 1,037
- **Last Modified**: 2025-11-19T02:13:24.488585
- **Extension**: `.ts`

## Original Source

```typescript
import { RowSelectionState } from '@tanstack/react-table';
import { isEmpty } from 'lodash';
import { useCallback, useMemo, useState } from 'react';

export function useRowSelection() {
  const [rowSelection, setRowSelection] = useState<RowSelectionState>({});

  const clearRowSelection = useCallback(() => {
    setRowSelection({});
  }, []);

  const selectedCount = useMemo(() => {
    return Object.keys(rowSelection).length;
  }, [rowSelection]);

  return {
    rowSelection,
    setRowSelection,
    rowSelectionIsEmpty: isEmpty(rowSelection),
    clearRowSelection,
    selectedCount,
  };
}

export type UseRowSelectionType = ReturnType<typeof useRowSelection>;

export function useSelectedIds<T extends Array<{ id: string }>>(
  rowSelection: RowSelectionState,
  list: T,
) {
  const selectedIds = useMemo(() => {
    const indexes = Object.keys(rowSelection);
    return list
      .filter((x, idx) => indexes.some((y) => Number(y) === idx))
      .map((x) => x.id);
  }, [list, rowSelection]);

  return { selectedIds };
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/hooks/logic-hooks/use-row-selection.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (3): useRowSelection, type, useSelectedIds
**Imports** (3): @tanstack/react-table, lodash, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@tanstack/react-table`
- `lodash`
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

- Potential test files: `web/src/hooks/logic-hooks/use-row-selection.ts`, `web/src/hooks/logic-hooks/use-row-selection.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [use-row-selection.ts_kw.md](./use-row-selection.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.863124*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
