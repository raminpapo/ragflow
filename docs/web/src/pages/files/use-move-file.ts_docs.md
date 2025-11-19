# File Documentation: use-move-file.ts

## File Metadata
- **Path**: `web/src/pages/files/use-move-file.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,661 bytes (1.62 KB)
- **Lines**: 61
- **Words**: 121
- **Characters**: 1,661
- **Last Modified**: 2025-11-19T02:13:24.770588
- **Extension**: `.ts`

## Original Source

```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { UseRowSelectionType } from '@/hooks/logic-hooks/use-row-selection';
import { useMoveFile } from '@/hooks/use-file-request';
import { useCallback, useRef, useState } from 'react';

export const useHandleMoveFile = ({
  clearRowSelection,
}: Pick<UseRowSelectionType, 'clearRowSelection'>) => {
  const {
    visible: moveFileVisible,
    hideModal: hideMoveFileModal,
    showModal: showMoveFileModal,
  } = useSetModalState();
  const { moveFile, loading } = useMoveFile();
  const [sourceFileIds, setSourceFileIds] = useState<string[]>([]);
  const isBulkRef = useRef(false);

  const onMoveFileOk = useCallback(
    async (targetFolderId: string) => {
      const ret = await moveFile({
        src_file_ids: sourceFileIds,
        dest_file_id: targetFolderId,
      });

      if (ret === 0) {
        if (isBulkRef.current) {
          clearRowSelection();
        }
        hideMoveFileModal();
      }
      return ret;
    },
    [moveFile, sourceFileIds, hideMoveFileModal, clearRowSelection],
  );

  const handleShowMoveFileModal = useCallback(
    (ids: string[], isBulk = false) => {
      isBulkRef.current = isBulk;
      setSourceFileIds(ids);
      showMoveFileModal();
    },
    [showMoveFileModal],
  );

  return {
    initialValue: '',
    moveFileLoading: loading,
    onMoveFileOk,
    moveFileVisible,
    hideMoveFileModal,
    showMoveFileModal: handleShowMoveFileModal,
  };
};

export type UseMoveDocumentReturnType = ReturnType<typeof useHandleMoveFile>;

export type UseMoveDocumentShowType = Pick<
  ReturnType<typeof useHandleMoveFile>,
  'showMoveFileModal'
>;

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/files/use-move-file.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (3): useHandleMoveFile, type, type
**Imports** (4): @/hooks/common-hooks, @/hooks/logic-hooks/use-row-selection, @/hooks/use-file-request, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/common-hooks`
- `@/hooks/logic-hooks/use-row-selection`
- `@/hooks/use-file-request`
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

- Potential test files: `web/src/pages/files/use-move-file.ts`, `web/src/pages/files/use-move-file.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [use-move-file.ts_kw.md](./use-move-file.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.674262*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
