# Documentation: use-select-filters.ts

**Path**: `web/src/pages/dataset/dataset/use-select-filters.ts`  
**Lines**: 37  
**Size**: 1190 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { FilterCollection } from '@/components/list-filter-bar/interface';
import { useTranslate } from '@/hooks/common-hooks';
import { useGetDocumentFilter } from '@/hooks/use-document-request';
import { useMemo } from 'react';

export function useSelectDatasetFilters() {
  const { t } = useTranslate('knowledgeDetails');
  const { filter, onOpenChange } = useGetDocumentFilter();

  const fileTypes = useMemo(() => {
    if (filter.suffix) {
      return Object.keys(filter.suffix).map((x) => ({
        id: x,
        label: x.toUpperCase(),
        count: filter.suffix[x],
      }));
    }
  }, [filter.suffix]);
  const fileStatus = useMemo(() => {
    if (filter.run_status) {
      return Object.keys(filter.run_status).map((x) => ({
        id: x,
        label: t(`runningStatus${x}`),
        count: filter.run_status[x as unknown as number],
      }));
    }
  }, [filter.run_status, t]);
  const filters: FilterCollection[] = useMemo(() => {
    return [
      { field: 'type', label: 'File Type', list: fileTypes },
      { field: 'run', label: 'Status', list: fileStatus },
    ] as FilterCollection[];
  }, [fileStatus, fileTypes]);

  return { filters, onOpenChange };
}

```

## Overview

**Imports** (4 total):
```typescript
import { FilterCollection } from '@/components/list-filter-bar/interface';
import { useTranslate } from '@/hooks/common-hooks';
import { useGetDocumentFilter } from '@/hooks/use-document-request';
import { useMemo } from 'react';
```

**Functions/Constants** (4): useSelectDatasetFilters, fileTypes, fileStatus, filters


## Detailed Component Walkthrough

### `useSelectDatasetFilters`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/components/list-filter-bar/interface, @/hooks/common-hooks, @/hooks/use-document-request, react

**Related Files in `web/src/pages/dataset/dataset/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-select-filters.ts`, `use-select-filters_test.ts`