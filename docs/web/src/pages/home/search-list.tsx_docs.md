# File Documentation: search-list.tsx

## File Metadata
- **Path**: `web/src/pages/home/search-list.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,655 bytes (1.62 KB)
- **Lines**: 54
- **Words**: 120
- **Characters**: 1,655
- **Last Modified**: 2025-11-19T02:13:24.773588
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/home/search-list.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): SearchList
**Imports** (7): @/components/home-card, @/components/icon-font, @/components/more-button, @/components/rename-dialog, @/hooks/logic-hooks/navigate-hooks, ../next-searches/hooks, ../next-searches/search-dropdown

## Detailed Component Breakdown

### Component/Function: `SearchList`


## Dependencies & Imports

- `../next-searches/hooks`
- `../next-searches/search-dropdown`
- `@/components/home-card`
- `@/components/icon-font`
- `@/components/more-button`
- `@/components/rename-dialog`
- `@/hooks/logic-hooks/navigate-hooks`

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

- Potential test files: `web/src/pages/home/search-list.tsx`, `web/src/pages/home/search-list.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [search-list.tsx_kw.md](./search-list.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.714464*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
