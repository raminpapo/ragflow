# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/next-search/share/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,112 bytes (2.06 KB)
- **Lines**: 67
- **Words**: 164
- **Characters**: 2,112
- **Last Modified**: 2025-11-19T02:13:24.795588
- **Extension**: `.tsx`

## Original Source

```tsx
import { RAGFlowAvatar } from '@/components/ragflow-avatar';
import i18n from '@/locales/config';
import { useEffect, useState } from 'react';
import {
  ISearchAppDetailProps,
  useFetchSearchDetail,
} from '../../next-searches/hooks';
import { useCheckSettings, useGetSharedSearchParams } from '../hooks';
import '../index.less';
import SearchHome from '../search-home';
import SearchingPage from '../searching';
export default function ShareSeachPage() {
  const { tenantId, locale, visibleAvatar } = useGetSharedSearchParams();
  const {
    data: searchData = {
      search_config: { kb_ids: [] },
    } as unknown as ISearchAppDetailProps,
  } = useFetchSearchDetail(tenantId as string);
  const [isSearching, setIsSearching] = useState(false);
  const [searchText, setSearchText] = useState('');
  const { openSetting: canSearch } = useCheckSettings(
    searchData as ISearchAppDetailProps,
  );

  useEffect(() => {
    if (locale && i18n.language !== locale) {
      i18n.changeLanguage(locale);
    }
  }, [locale]);
  return (
    <>
      {visibleAvatar && (
        <div className="flex justify-start items-center gap-2 mx-6 mt-6 text-text-primary">
          <RAGFlowAvatar
            className="size-6"
            avatar={searchData.avatar}
            name={searchData.name}
          ></RAGFlowAvatar>
          <div>{searchData.name}</div>
        </div>
      )}
      {/* <SearchingView {...searchingParam} searchData={searchData} />; */}
      {!isSearching && (
        <div className="animate-fade-in-down">
          <SearchHome
            setIsSearching={setIsSearching}
            isSearching={isSearching}
            searchText={searchText}
            setSearchText={setSearchText}
            canSearch={!canSearch}
          />
        </div>
      )}
      {isSearching && (
        <div className="animate-fade-in-up">
          <SearchingPage
            setIsSearching={setIsSearching}
            searchText={searchText}
            setSearchText={setSearchText}
            data={searchData as ISearchAppDetailProps}
          />
        </div>
      )}
    </>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/next-search/share/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ShareSeachPage
**Imports** (6): @/components/ragflow-avatar, @/locales/config, react, ../hooks, ../search-home, ../searching

## Detailed Component Breakdown

### Component/Function: `ShareSeachPage`


## Dependencies & Imports

- `../hooks`
- `../search-home`
- `../searching`
- `@/components/ragflow-avatar`
- `@/locales/config`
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

- Potential test files: `web/src/pages/next-search/share/index.tsx`, `web/src/pages/next-search/share/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.935577*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
