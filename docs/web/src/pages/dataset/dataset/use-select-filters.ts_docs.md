# File Documentation: use-select-filters.ts

## File Metadata
- **Path**: `web/src/pages/dataset/dataset/use-select-filters.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,190 bytes (1.16 KB)
- **Lines**: 37
- **Words**: 115
- **Characters**: 1,190
- **Last Modified**: 2025-11-19T02:13:24.747588
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataset/dataset/use-select-filters.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useSelectDatasetFilters
**Imports** (4): @/components/list-filter-bar/interface, @/hooks/common-hooks, @/hooks/use-document-request, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/list-filter-bar/interface`
- `@/hooks/common-hooks`
- `@/hooks/use-document-request`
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

- Potential test files: `web/src/pages/dataset/dataset/use-select-filters.ts`, `web/src/pages/dataset/dataset/use-select-filters.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [use-select-filters.ts_kw.md](./use-select-filters.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.458864*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
