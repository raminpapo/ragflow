# Documentation: use-handle-filter-submit.ts

**Path**: `web/src/components/list-filter-bar/use-handle-filter-submit.ts`  
**Lines**: 18  
**Size**: 572 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useGetPaginationWithRouter } from '@/hooks/logic-hooks';
import { useCallback, useState } from 'react';
import { FilterChange, FilterValue } from './interface';

export function useHandleFilterSubmit() {
  const [filterValue, setFilterValue] = useState<FilterValue>({});
  const { setPagination } = useGetPaginationWithRouter();
  const handleFilterSubmit: FilterChange = useCallback(
    (value) => {
      setFilterValue(value);
      setPagination({ page: 1 });
    },
    [setPagination],
  );

  return { filterValue, setFilterValue, handleFilterSubmit };
}

```

## Overview

**Imports** (3 total):
```typescript
import { useGetPaginationWithRouter } from '@/hooks/logic-hooks';
import { useCallback, useState } from 'react';
import { FilterChange, FilterValue } from './interface';
```

**Functions/Constants** (2): useHandleFilterSubmit, handleFilterSubmit


## Detailed Component Walkthrough

### `useHandleFilterSubmit`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/logic-hooks, react
**Relative Imports** (1): ./interface

**Related Files in `web/src/components/list-filter-bar/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-handle-filter-submit.ts`, `use-handle-filter-submit_test.ts`