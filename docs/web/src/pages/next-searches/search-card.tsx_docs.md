# Documentation: search-card.tsx

**Path**: `web/src/pages/next-searches/search-card.tsx`  
**Lines**: 29  
**Size**: 803 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { HomeCard } from '@/components/home-card';
import { MoreButton } from '@/components/more-button';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { ISearchAppProps } from './hooks';
import { SearchDropdown } from './search-dropdown';

interface IProps {
  data: ISearchAppProps;
  showSearchRenameModal: (data: ISearchAppProps) => void;
}
export function SearchCard({ data, showSearchRenameModal }: IProps) {
  const { navigateToSearch } = useNavigatePage();

  return (
    <HomeCard
      data={data}
      moreDropdown={
        <SearchDropdown
          dataset={data}
          showSearchRenameModal={showSearchRenameModal}
        >
          <MoreButton></MoreButton>
        </SearchDropdown>
      }
      onClick={navigateToSearch(data?.id)}
    />
  );
}

```

## Overview

**Imports** (5 total):
```typescript
import { HomeCard } from '@/components/home-card';
import { MoreButton } from '@/components/more-button';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { ISearchAppProps } from './hooks';
import { SearchDropdown } from './search-dropdown';
```

**Interfaces** (1): IProps

**Functions/Constants** (1): SearchCard


## Detailed Component Walkthrough

### `SearchCard`
**Type**: Function/Component
**Parameters**: `{ data, showSearchRenameModal }: IProps`


## Dependencies and Relationships

**External Dependencies** (3): @/components/home-card, @/components/more-button, @/hooks/logic-hooks/navigate-hooks
**Relative Imports** (2): ./hooks, ./search-dropdown

**Related Files in `web/src/pages/next-searches/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_search-card.tsx`, `search-card_test.tsx`