# File Documentation: list-filter-util.ts

## File Metadata
- **Path**: `web/src/utils/list-filter-util.ts`
- **Type**: TypeScript Source Code
- **Size**: 704 bytes (0.69 KB)
- **Lines**: 30
- **Words**: 79
- **Characters**: 704
- **Last Modified**: 2025-11-19T02:13:24.856589
- **Extension**: `.ts`

## Original Source

```typescript
export type FilterType = {
  id: string;
  label: string;
  count: number;
};

export function groupListByType<T extends Record<string, any>>(
  list: T[],
  idField: string,
  labelField: string,
) {
  const fileTypeList: FilterType[] = [];
  list.forEach((x) => {
    const item = fileTypeList.find((y) => y.id === x[idField]);
    if (!item) {
      fileTypeList.push({ id: x[idField], label: x[labelField], count: 1 });
    } else {
      item.count += 1;
    }
  });

  return fileTypeList;
}

export function buildOwnersFilter<T extends Record<string, any>>(list: T[]) {
  const owners = groupListByType(list, 'tenant_id', 'nickname');

  return { field: 'owner', list: owners, label: 'Owner' };
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/utils/list-filter-util.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (3): type, groupListByType, buildOwnersFilter

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

No dependencies detected.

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

- Potential test files: `web/src/utils/list-filter-util.ts`, `web/src/utils/list-filter-util.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [list-filter-util.ts_kw.md](./list-filter-util.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.462936*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
