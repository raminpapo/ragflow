# File Documentation: dataset-dropdown.tsx

## File Metadata
- **Path**: `web/src/pages/datasets/dataset-dropdown.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,020 bytes (1.97 KB)
- **Lines**: 65
- **Words**: 137
- **Characters**: 2,020
- **Last Modified**: 2025-11-19T02:13:24.754588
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
import { useDeleteKnowledge } from '@/hooks/use-knowledge-request';
import { IKnowledge } from '@/interfaces/database/knowledge';
import { PenLine, Trash2 } from 'lucide-react';
import { MouseEventHandler, PropsWithChildren, useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { useRenameDataset } from './use-rename-dataset';

export function DatasetDropdown({
  children,
  showDatasetRenameModal,
  dataset,
}: PropsWithChildren &
  Pick<ReturnType<typeof useRenameDataset>, 'showDatasetRenameModal'> & {
    dataset: IKnowledge;
  }) {
  const { t } = useTranslation();
  const { deleteKnowledge } = useDeleteKnowledge();

  const handleShowDatasetRenameModal: MouseEventHandler<HTMLDivElement> =
    useCallback(
      (e) => {
        e.stopPropagation();
        showDatasetRenameModal(dataset);
      },
      [dataset, showDatasetRenameModal],
    );

  const handleDelete: MouseEventHandler<HTMLDivElement> = useCallback(() => {
    deleteKnowledge(dataset.id);
  }, [dataset.id, deleteKnowledge]);

  return (
    <DropdownMenu>
      <DropdownMenuTrigger asChild>{children}</DropdownMenuTrigger>
      <DropdownMenuContent>
        <DropdownMenuItem onClick={handleShowDatasetRenameModal}>
          {t('common.rename')} <PenLine />
        </DropdownMenuItem>
        <DropdownMenuSeparator />
        <ConfirmDeleteDialog onOk={handleDelete}>
          <DropdownMenuItem
            className="text-state-error"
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

This is a TypeScript React Component located at `web/src/pages/datasets/dataset-dropdown.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): DatasetDropdown
**Imports** (7): @/components/confirm-delete-dialog, @/hooks/use-knowledge-request, @/interfaces/database/knowledge, lucide-react, react, react-i18next, ./use-rename-dataset

## Detailed Component Breakdown

### Component/Function: `DatasetDropdown`


## Dependencies & Imports

- `./use-rename-dataset`
- `@/components/confirm-delete-dialog`
- `@/hooks/use-knowledge-request`
- `@/interfaces/database/knowledge`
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

- Potential test files: `web/src/pages/datasets/dataset-dropdown.tsx`, `web/src/pages/datasets/dataset-dropdown.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [dataset-dropdown.tsx_kw.md](./dataset-dropdown.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.531691*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
