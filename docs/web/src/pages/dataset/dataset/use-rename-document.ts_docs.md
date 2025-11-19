# File Documentation: use-rename-document.ts

## File Metadata
- **Path**: `web/src/pages/dataset/dataset/use-rename-document.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,231 bytes (1.20 KB)
- **Lines**: 50
- **Words**: 97
- **Characters**: 1,231
- **Last Modified**: 2025-11-19T02:13:24.746588
- **Extension**: `.ts`

## Original Source

```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useSaveDocumentName } from '@/hooks/use-document-request';
import { IDocumentInfo } from '@/interfaces/database/document';
import { useCallback, useState } from 'react';

export const useRenameDocument = () => {
  const { saveName, loading } = useSaveDocumentName();
  const [record, setRecord] = useState<IDocumentInfo>();

  const {
    visible: renameVisible,
    hideModal: hideRenameModal,
    showModal: showRenameModal,
  } = useSetModalState();

  const onRenameOk = useCallback(
    async (name: string) => {
      if (record?.id) {
        const ret = await saveName({ documentId: record.id, name });
        if (ret === 0) {
          hideRenameModal();
        }
      }
    },
    [record?.id, saveName, hideRenameModal],
  );

  const handleShow = useCallback(
    (row: IDocumentInfo) => {
      setRecord(row);
      showRenameModal();
    },
    [showRenameModal],
  );

  return {
    renameLoading: loading,
    onRenameOk,
    renameVisible,
    hideRenameModal,
    showRenameModal: handleShow,
    initialName: record?.name,
  };
};

export type UseRenameDocumentShowType = Pick<
  ReturnType<typeof useRenameDocument>,
  'showRenameModal'
>;

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataset/dataset/use-rename-document.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): useRenameDocument, type
**Imports** (4): @/hooks/common-hooks, @/hooks/use-document-request, @/interfaces/database/document, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/common-hooks`
- `@/hooks/use-document-request`
- `@/interfaces/database/document`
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

- Potential test files: `web/src/pages/dataset/dataset/use-rename-document.ts`, `web/src/pages/dataset/dataset/use-rename-document.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [use-rename-document.ts_kw.md](./use-rename-document.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.448985*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
