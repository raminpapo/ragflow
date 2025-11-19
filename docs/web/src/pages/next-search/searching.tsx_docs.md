# Documentation: searching.tsx

**Path**: `web/src/pages/next-search/searching.tsx`  
**Lines**: 31  
**Size**: 757 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { Dispatch, SetStateAction } from 'react';
import { ISearchAppDetailProps } from '../next-searches/hooks';
import { useSearching } from './hooks';
import './index.less';
import SearchingView from './search-view';
export default function SearchingPage({
  searchText,
  data: searchData,
  setIsSearching,
  setSearchText,
}: {
  searchText: string;
  setIsSearching: Dispatch<SetStateAction<boolean>>;
  setSearchText: Dispatch<SetStateAction<string>>;
  data: ISearchAppDetailProps;
}) {
  const searchingParam = useSearching({
    searchText,
    data: searchData,
    setIsSearching,
    setSearchText,
  });
  return (
    <SearchingView
      {...searchingParam}
      searchData={searchData}
      setIsSearching={setIsSearching}
    />
  );
}

```

## Overview

**Imports** (5 total):
```typescript
import { Dispatch, SetStateAction } from 'react';
import { ISearchAppDetailProps } from '../next-searches/hooks';
import { useSearching } from './hooks';
import './index.less';
import SearchingView from './search-view';
```

**Functions/Constants** (2): SearchingPage, searchingParam


## Detailed Component Walkthrough

### `SearchingPage`
**Type**: Function/Component
**Parameters**: `{
  searchText,
  data: searchData,
  setIsSearching,
  setSearchText,
}: {
  searchText: string;
  setIsSearching: Dispatch<SetStateAction<boolean>>;
  setSearchText: Dispatch<SetStateAction<string>>;
  data: ISearchAppDetailProps;
}`


## Dependencies and Relationships

**External Dependencies** (1): react
**Relative Imports** (3): ../next-searches/hooks, ./hooks, ./search-view

**Related Files in `web/src/pages/next-search/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_searching.tsx`, `searching_test.tsx`