# File Documentation: use-create-folder.ts

## File Metadata
- **Path**: `web/src/pages/files/use-create-folder.ts`
- **Type**: TypeScript Source Code
- **Size**: 896 bytes (0.88 KB)
- **Lines**: 34
- **Words**: 66
- **Characters**: 896
- **Last Modified**: 2025-11-19T02:13:24.769588
- **Extension**: `.ts`

## Original Source

```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useCreateFolder } from '@/hooks/use-file-request';
import { useCallback } from 'react';
import { useGetFolderId } from './hooks';

export const useHandleCreateFolder = () => {
  const {
    visible: folderCreateModalVisible,
    hideModal: hideFolderCreateModal,
    showModal: showFolderCreateModal,
  } = useSetModalState();
  const { createFolder, loading } = useCreateFolder();
  const id = useGetFolderId();

  const onFolderCreateOk = useCallback(
    async (name: string) => {
      const ret = await createFolder({ parentId: id, name });

      if (ret === 0) {
        hideFolderCreateModal();
      }
    },
    [createFolder, hideFolderCreateModal, id],
  );

  return {
    folderCreateLoading: loading,
    onFolderCreateOk,
    folderCreateModalVisible,
    hideFolderCreateModal,
    showFolderCreateModal,
  };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/files/use-create-folder.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useHandleCreateFolder
**Imports** (4): @/hooks/common-hooks, @/hooks/use-file-request, react, ./hooks

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./hooks`
- `@/hooks/common-hooks`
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

- Potential test files: `web/src/pages/files/use-create-folder.ts`, `web/src/pages/files/use-create-folder.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [use-create-folder.ts_kw.md](./use-create-folder.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.665335*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
