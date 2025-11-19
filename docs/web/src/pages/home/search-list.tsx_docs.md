# Documentation: search-list.tsx

**Path**: `web/src/pages/home/search-list.tsx`  
**Lines**: 54  
**Size**: 1655 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { HomeCard } from '@/components/home-card';
import { IconFont } from '@/components/icon-font';
import { MoreButton } from '@/components/more-button';
import { RenameDialog } from '@/components/rename-dialog';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useFetchSearchList, useRenameSearch } from '../next-searches/hooks';
import { SearchDropdown } from '../next-searches/search-dropdown';

export function SearchList() {
  const { data, refetch: refetchList } = useFetchSearchList();
  const { navigateToSearch } = useNavigatePage();
  const {
    openCreateModal,
    showSearchRenameModal,
    hideSearchRenameModal,
    searchRenameLoading,
    onSearchRenameOk,
    initialSearchName,
  } = useRenameSearch();
  const onSearchRenameConfirm = (name: string) => {
    onSearchRenameOk(name, () => {
      refetchList();
    });
  };
  return (
    <>
      {data?.data.search_apps.slice(0, 10).map((x) => (
        <HomeCard
          key={x.id}
          data={x}
          onClick={navigateToSearch(x.id)}
          moreDropdown={
            <SearchDropdown
              dataset={x}
              showSearchRenameModal={showSearchRenameModal}
            >
              <MoreButton></MoreButton>
            </SearchDropdown>
          }
        ></HomeCard>
      ))}
      {openCreateModal && (
        <RenameDialog
          hideModal={hideSearchRenameModal}
          onOk={onSearchRenameConfirm}
          initialName={initialSearchName}
          loading={searchRenameLoading}
          title={<IconFont name="search" className="size-6"></IconFont>}
        ></RenameDialog>
      )}
    </>
  );
}

```

## Overview

**Imports** (7 total):
```typescript
import { HomeCard } from '@/components/home-card';
import { IconFont } from '@/components/icon-font';
import { MoreButton } from '@/components/more-button';
import { RenameDialog } from '@/components/rename-dialog';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useFetchSearchList, useRenameSearch } from '../next-searches/hooks';
import { SearchDropdown } from '../next-searches/search-dropdown';
```

**Functions/Constants** (2): SearchList, onSearchRenameConfirm


## Detailed Component Walkthrough

### `SearchList`
**Type**: Function/Component

### `onSearchRenameConfirm`
**Type**: Function/Component
**Parameters**: `name: string`


## Dependencies and Relationships

**External Dependencies** (5): @/components/home-card, @/components/icon-font, @/components/more-button, @/components/rename-dialog, @/hooks/logic-hooks/navigate-hooks
**Relative Imports** (2): ../next-searches/hooks, ../next-searches/search-dropdown

**Related Files in `web/src/pages/home/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_search-list.tsx`, `search-list_test.tsx`