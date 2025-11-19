# Documentation: use-row-selection.ts

**Path**: `web/src/hooks/logic-hooks/use-row-selection.ts`  
**Lines**: 40  
**Size**: 1037 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (3 total):
```typescript
import { RowSelectionState } from '@tanstack/react-table';
import { isEmpty } from 'lodash';
import { useCallback, useMemo, useState } from 'react';
```

**Type Definitions** (1): UseRowSelectionType

**Functions/Constants** (6): useRowSelection, clearRowSelection, selectedCount, useSelectedIds, selectedIds, indexes


## Detailed Component Walkthrough

### `useRowSelection`
**Type**: Function/Component

### `useSelectedIds`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @tanstack/react-table, lodash, react

**Related Files in `web/src/hooks/logic-hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-row-selection.ts`, `use-row-selection_test.ts`