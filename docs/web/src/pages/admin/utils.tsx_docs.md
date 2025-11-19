# File Documentation: utils.tsx

## File Metadata
- **Path**: `web/src/pages/admin/utils.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,174 bytes (2.12 KB)
- **Lines**: 81
- **Words**: 210
- **Characters**: 2,174
- **Last Modified**: 2025-11-19T02:13:24.559586
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  ColumnFilterAutoRemoveTestFn,
  FilterFn,
  Row,
  RowData,
  SortDirection,
  TransformFilterValueFn,
} from '@tanstack/react-table';
import { LucideSortAsc, LucideSortDesc } from 'lucide-react';
import { DefaultValues } from 'react-hook-form';

type AsyncDefaultValues<TValues> = (payload?: unknown) => Promise<TValues>;

export function formMergeDefaultValues<T>(
  ...parts: (DefaultValues<T> | AsyncDefaultValues<T> | undefined)[]
): (payload?: unknown) => Promise<Required<T>> {
  return async (payload?: unknown) => {
    if (parts.length === 0) {
      return {} as DefaultValues<T>;
    }

    if (parts.length === 1) {
      return typeof parts[0] === 'function'
        ? await parts[0](payload)
        : parts[0];
    }

    return Object.assign(
      // @ts-ignore
      ...(await Promise.all(
        parts.map((p) => (typeof p === 'function' ? p(payload) : p)),
      )),
    );
  };
}

export function parseBooleanish(value: any): boolean {
  return typeof value === 'string'
    ? /^(1|[Tt]rue|[Oo]n|[Yy](es)?)$/.test(value)
    : !!value;
}

export function createFuzzySearchFn<TData extends RowData>(
  columns: (keyof TData)[] = [],
) {
  return (row: Row<TData>, columnId: string, filterValue: string) => {
    const searchText = filterValue.trim().toLowerCase();

    return columns
      .map((n) =>
        row
          .getValue<string>(n as string)
          .trim()
          .toLowerCase(),
      )
      .some((v) => v.includes(searchText));
  };
}

export function createColumnFilterFn<TData extends RowData>(
  filterFn: FilterFn<TData>,
  options: {
    resolveFilterValue?: TransformFilterValueFn<TData>;
    autoRemove?: ColumnFilterAutoRemoveTestFn<TData>;
  },
) {
  return Object.assign(filterFn, options) as FilterFn<TData>;
}

export function getSortIcon(sorting: false | SortDirection) {
  return {
    asc: <LucideSortAsc />,
    desc: <LucideSortDesc />,
  }[sorting as string];
}

export const PERMISSION_TYPES = ['enable', 'read', 'write', 'share'] as const;
export const EMPTY_DATA = Object.freeze<any[]>([]) as any[];
export const IS_ENTERPRISE =
  process.env.UMI_APP_RAGFLOW_ENTERPRISE === 'RAGFLOW_ENTERPRISE';

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/admin/utils.tsx`.

Contains 0 class(es) and approximately 5 function(s).

## Structure Analysis

**Exports** (8): formMergeDefaultValues, parseBooleanish, createFuzzySearchFn, createColumnFilterFn, getSortIcon, PERMISSION_TYPES, EMPTY_DATA, IS_ENTERPRISE
**Imports** (2): lucide-react, react-hook-form

## Detailed Component Breakdown

### Component/Function: `PERMISSION_TYPES`

### Component/Function: `EMPTY_DATA`

### Component/Function: `IS_ENTERPRISE`


## Dependencies & Imports

- `lucide-react`
- `react-hook-form`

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

- Potential test files: `web/src/pages/admin/utils.tsx`, `web/src/pages/admin/utils.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

18 keywords identified. See [utils.tsx_kw.md](./utils.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.599914*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
