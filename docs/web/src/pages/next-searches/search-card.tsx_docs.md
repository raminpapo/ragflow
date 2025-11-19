# File Documentation: search-card.tsx

## File Metadata
- **Path**: `web/src/pages/next-searches/search-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 803 bytes (0.78 KB)
- **Lines**: 29
- **Words**: 63
- **Characters**: 803
- **Last Modified**: 2025-11-19T02:13:24.796588
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/next-searches/search-card.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): SearchCard
**Imports** (5): @/components/home-card, @/components/more-button, @/hooks/logic-hooks/navigate-hooks, ./hooks, ./search-dropdown

## Detailed Component Breakdown

### Component/Function: `SearchCard`


## Dependencies & Imports

- `./hooks`
- `./search-dropdown`
- `@/components/home-card`
- `@/components/more-button`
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

- Potential test files: `web/src/pages/next-searches/search-card.tsx`, `web/src/pages/next-searches/search-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [search-card.tsx_kw.md](./search-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.946728*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
