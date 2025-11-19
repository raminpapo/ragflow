# Documentation: use-pagination.ts

**Path**: `web/src/hooks/logic-hooks/use-pagination.ts`  
**Lines**: 25  
**Size**: 579 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useCallback, useMemo, useState } from 'react';

export function useClientPagination(list: Array<any>) {
  const [page, setPage] = useState(1);
  const [pageSize, setPageSize] = useState(10);

  const onPaginationChange = useCallback((page: number, pageSize: number) => {
    setPage(page);
    setPageSize(pageSize);
  }, []);

  const pagedList = useMemo(() => {
    return list?.slice((page - 1) * pageSize, page * pageSize);
  }, [list, page, pageSize]);

  return {
    page,
    pageSize,
    setPage,
    setPageSize,
    onPaginationChange,
    pagedList,
  };
}

```

## Overview

**Imports** (1 total):
```typescript
import { useCallback, useMemo, useState } from 'react';
```

**Functions/Constants** (3): useClientPagination, onPaginationChange, pagedList


## Detailed Component Walkthrough

### `useClientPagination`
**Type**: Function/Component
**Parameters**: `list: Array<any>`


## Dependencies and Relationships

**External Dependencies** (1): react

**Related Files in `web/src/hooks/logic-hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-pagination.ts`, `use-pagination_test.ts`