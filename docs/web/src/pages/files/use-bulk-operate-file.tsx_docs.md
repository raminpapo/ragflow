# File Documentation: use-bulk-operate-file.tsx

## File Metadata
- **Path**: `web/src/pages/files/use-bulk-operate-file.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,281 bytes (1.25 KB)
- **Lines**: 49
- **Words**: 107
- **Characters**: 1,281
- **Last Modified**: 2025-11-19T02:13:24.769588
- **Extension**: `.tsx`

## Original Source

```tsx
import { useSelectedIds } from '@/hooks/logic-hooks/use-row-selection';
import { IFile } from '@/interfaces/database/file-manager';
import { OnChangeFn, RowSelectionState } from '@tanstack/react-table';
import { FolderInput, Trash2 } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { useHandleDeleteFile } from './use-delete-file';
import { UseMoveDocumentShowType } from './use-move-file';

export function useBulkOperateFile({
  files,
  rowSelection,
  showMoveFileModal,
  setRowSelection,
}: {
  files: IFile[];
  rowSelection: RowSelectionState;
  setRowSelection: OnChangeFn<RowSelectionState>;
} & UseMoveDocumentShowType) {
  const { t } = useTranslation();

  const { selectedIds } = useSelectedIds(rowSelection, files);

  const { handleRemoveFile } = useHandleDeleteFile();

  const list = [
    {
      id: 'move',
      label: t('common.move'),
      icon: <FolderInput />,
      onClick: () => {
        showMoveFileModal(selectedIds, true);
      },
    },
    {
      id: 'delete',
      label: t('common.delete'),
      icon: <Trash2 />,
      onClick: async () => {
        const code = await handleRemoveFile(selectedIds);
        if (code === 0) {
          setRowSelection({});
        }
      },
    },
  ];

  return { list };
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/files/use-bulk-operate-file.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useBulkOperateFile
**Imports** (7): @/hooks/logic-hooks/use-row-selection, @/interfaces/database/file-manager, @tanstack/react-table, lucide-react, react-i18next, ./use-delete-file, ./use-move-file

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./use-delete-file`
- `./use-move-file`
- `@/hooks/logic-hooks/use-row-selection`
- `@/interfaces/database/file-manager`
- `@tanstack/react-table`
- `lucide-react`
- `react-i18next`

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

- Potential test files: `web/src/pages/files/use-bulk-operate-file.tsx`, `web/src/pages/files/use-bulk-operate-file.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [use-bulk-operate-file.tsx_kw.md](./use-bulk-operate-file.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.661313*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
