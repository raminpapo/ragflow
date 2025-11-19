# Documentation: list-filter-util.ts

**Path**: `web/src/utils/list-filter-util.ts`  
**Lines**: 30  
**Size**: 704 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Type Definitions** (1): FilterType

**Functions/Constants** (5): groupListByType, fileTypeList, item, buildOwnersFilter, owners


## Detailed Component Walkthrough

### `groupListByType`
**Type**: Function/Component

### `buildOwnersFilter`
**Type**: Function/Component


## Dependencies and Relationships


**Related Files in `web/src/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_list-filter-util.ts`, `list-filter-util_test.ts`