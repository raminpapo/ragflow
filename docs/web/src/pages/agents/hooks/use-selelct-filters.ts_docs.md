# Documentation: use-selelct-filters.ts

**Path**: `web/src/pages/agents/hooks/use-selelct-filters.ts`  
**Lines**: 24  
**Size**: 679 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { FilterCollection } from '@/components/list-filter-bar/interface';
import { useFetchAgentList } from '@/hooks/use-agent-request';
import { buildOwnersFilter, groupListByType } from '@/utils/list-filter-util';
import { useMemo } from 'react';

export function useSelectFilters() {
  const { data } = useFetchAgentList({});

  const canvasCategory = useMemo(() => {
    return groupListByType(data.canvas, 'canvas_category', 'canvas_category');
  }, [data.canvas]);

  const filters: FilterCollection[] = [
    buildOwnersFilter(data.canvas),
    {
      field: 'canvasCategory',
      list: canvasCategory,
      label: 'Canvas category',
    },
  ];

  return filters;
}

```

## Overview

**Imports** (4 total):
```typescript
import { FilterCollection } from '@/components/list-filter-bar/interface';
import { useFetchAgentList } from '@/hooks/use-agent-request';
import { buildOwnersFilter, groupListByType } from '@/utils/list-filter-util';
import { useMemo } from 'react';
```

**Functions/Constants** (3): useSelectFilters, canvasCategory, filters


## Detailed Component Walkthrough

### `useSelectFilters`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/components/list-filter-bar/interface, @/hooks/use-agent-request, @/utils/list-filter-util, react

**Related Files in `web/src/pages/agents/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-selelct-filters.ts`, `use-selelct-filters_test.ts`