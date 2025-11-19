# File Documentation: search-dropdown.tsx

## File Metadata
- **Path**: `web/src/pages/next-searches/search-dropdown.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,878 bytes (1.83 KB)
- **Lines**: 61
- **Words**: 124
- **Characters**: 1,878
- **Last Modified**: 2025-11-19T02:13:24.797588
- **Extension**: `.tsx`

## Original Source

```tsx
import { ConfirmDeleteDialog } from '@/components/confirm-delete-dialog';
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu';
import { PenLine, Trash2 } from 'lucide-react';
import { MouseEventHandler, PropsWithChildren, useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { ISearchAppProps, useDeleteSearch } from './hooks';

export function SearchDropdown({
  children,
  dataset,
  showSearchRenameModal,
}: PropsWithChildren & {
  dataset: ISearchAppProps;
  showSearchRenameModal: (dataset: ISearchAppProps) => void;
}) {
  const { t } = useTranslation();
  const { deleteSearch } = useDeleteSearch();
  const handleShowChatRenameModal: MouseEventHandler<HTMLDivElement> =
    useCallback(
      (e) => {
        e.stopPropagation();
        showSearchRenameModal(dataset);
      },
      [dataset, showSearchRenameModal],
    );
  const handleDelete: MouseEventHandler<HTMLDivElement> = useCallback(() => {
    deleteSearch({ search_id: dataset.id });
  }, [dataset.id, deleteSearch]);

  return (
    <DropdownMenu>
      <DropdownMenuTrigger asChild>{children}</DropdownMenuTrigger>
      <DropdownMenuContent>
        <DropdownMenuItem onClick={handleShowChatRenameModal}>
          {t('common.rename')} <PenLine />
        </DropdownMenuItem>
        <DropdownMenuSeparator />
        <ConfirmDeleteDialog onOk={handleDelete}>
          <DropdownMenuItem
            className="text-text-delete-red"
            onSelect={(e) => {
              e.preventDefault();
            }}
            onClick={(e) => {
              e.stopPropagation();
            }}
          >
            {t('common.delete')} <Trash2 />
          </DropdownMenuItem>
        </ConfirmDeleteDialog>
      </DropdownMenuContent>
    </DropdownMenu>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/next-searches/search-dropdown.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): SearchDropdown
**Imports** (5): @/components/confirm-delete-dialog, lucide-react, react, react-i18next, ./hooks

## Detailed Component Breakdown

### Component/Function: `SearchDropdown`


## Dependencies & Imports

- `./hooks`
- `@/components/confirm-delete-dialog`
- `lucide-react`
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

- Potential test files: `web/src/pages/next-searches/search-dropdown.tsx`, `web/src/pages/next-searches/search-dropdown.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [search-dropdown.tsx_kw.md](./search-dropdown.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.949621*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
