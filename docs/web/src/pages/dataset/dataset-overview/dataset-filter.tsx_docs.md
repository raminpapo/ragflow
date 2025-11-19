# Documentation: dataset-filter.tsx

**Path**: `web/src/pages/dataset/dataset-overview/dataset-filter.tsx`  
**Lines**: 92  
**Size**: 2778 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (8 total):
```typescript
import { FilterButton } from '@/components/list-filter-bar';
import {
import { Button } from '@/components/ui/button';
import { SearchInput } from '@/components/ui/input';
import { cn } from '@/lib/utils';
import { ChangeEventHandler, useMemo } from 'react';
import { useTranslation } from 'react-i18next';
import { LogTabs } from './dataset-common';
```

**Interfaces** (1): IProps

**Functions/Constants** (2): DatasetFilter, filterCount


## Detailed Component Walkthrough

### `DatasetFilter`
**Type**: Function/Component
**Parameters**: `
  props: IProps & Omit<CheckboxFormMultipleProps, 'setOpen'>,
`


## Dependencies and Relationships

**External Dependencies** (6): @/components/list-filter-bar, @/components/ui/button, @/components/ui/input, @/lib/utils, react, react-i18next
**Relative Imports** (1): ./dataset-common

**Related Files in `web/src/pages/dataset/dataset-overview/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_dataset-filter.tsx`, `dataset-filter_test.tsx`