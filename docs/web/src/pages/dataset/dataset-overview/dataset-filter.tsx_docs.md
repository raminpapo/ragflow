# File Documentation: dataset-filter.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/dataset-overview/dataset-filter.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,778 bytes (2.71 KB)
- **Lines**: 92
- **Words**: 258
- **Characters**: 2,778
- **Last Modified**: 2025-11-19T02:13:24.727587
- **Extension**: `.tsx`

## Original Source

```tsx
import { FilterButton } from '@/components/list-filter-bar';
import {
  CheckboxFormMultipleProps,
  FilterPopover,
} from '@/components/list-filter-bar/filter-popover';
import { Button } from '@/components/ui/button';
import { SearchInput } from '@/components/ui/input';
import { cn } from '@/lib/utils';
import { ChangeEventHandler, useMemo } from 'react';
import { useTranslation } from 'react-i18next';
import { LogTabs } from './dataset-common';

interface IProps {
  searchString?: string;
  onSearchChange?: ChangeEventHandler<HTMLInputElement>;
  active?: (typeof LogTabs)[keyof typeof LogTabs];
  setActive?: (active: (typeof LogTabs)[keyof typeof LogTabs]) => void;
}
const DatasetFilter = (
  props: IProps & Omit<CheckboxFormMultipleProps, 'setOpen'>,
) => {
  const {
    searchString,
    onSearchChange,
    value,
    onChange,
    filters,
    onOpenChange,
    active = LogTabs.FILE_LOGS,
    setActive,
    ...rest
  } = props;
  const { t } = useTranslation();
  const filterCount = useMemo(() => {
    return typeof value === 'object' && value !== null
      ? Object.values(value).reduce((pre, cur) => {
          return pre + cur.length;
        }, 0)
      : 0;
  }, [value]);
  return (
    <div className="flex items-center justify-between mb-4">
      <div className="flex space-x-2 bg-bg-card p-1 rounded-md">
        <Button
          className={cn(
            'px-4 py-2 rounded-md hover:text-text-primary hover:bg-bg-base',
            {
              'bg-bg-base text-text-primary': active === LogTabs.FILE_LOGS,
              'bg-transparent text-text-secondary ':
                active !== LogTabs.FILE_LOGS,
            },
          )}
          onClick={() => setActive?.(LogTabs.FILE_LOGS)}
        >
          {t('knowledgeDetails.fileLogs')}
        </Button>
        <Button
          className={cn(
            'px-4 py-2 rounded-md hover:text-text-primary hover:bg-bg-base',
            {
              'bg-bg-base text-text-primary': active === LogTabs.DATASET_LOGS,
              'bg-transparent text-text-secondary ':
                active !== LogTabs.DATASET_LOGS,
            },
          )}
          onClick={() => setActive?.(LogTabs.DATASET_LOGS)}
        >
          {t('knowledgeDetails.datasetLogs')}
        </Button>
      </div>
      <div className="flex items-center space-x-2">
        <FilterPopover
          value={value}
          onChange={onChange}
          filters={filters}
          onOpenChange={onOpenChange}
        >
          <FilterButton count={filterCount}></FilterButton>
        </FilterPopover>

        <SearchInput
          value={searchString}
          onChange={onSearchChange}
          className="w-32"
        ></SearchInput>
      </div>
    </div>
  );
};

export { DatasetFilter };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/dataset-overview/dataset-filter.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Imports** (7): @/components/list-filter-bar, @/components/ui/button, @/components/ui/input, @/lib/utils, react, react-i18next, ./dataset-common

## Detailed Component Breakdown

### Component/Function: `DatasetFilter`


## Dependencies & Imports

- `./dataset-common`
- `@/components/list-filter-bar`
- `@/components/ui/button`
- `@/components/ui/input`
- `@/lib/utils`
- `react-i18next`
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

- Potential test files: `web/src/pages/dataset/dataset-overview/dataset-filter.tsx`, `web/src/pages/dataset/dataset-overview/dataset-filter.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [dataset-filter.tsx_kw.md](./dataset-filter.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.219025*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
