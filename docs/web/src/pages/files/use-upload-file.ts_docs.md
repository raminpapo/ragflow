# File Documentation: use-upload-file.ts

## File Metadata
- **Path**: `web/src/pages/files/use-upload-file.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,055 bytes (1.03 KB)
- **Lines**: 37
- **Words**: 83
- **Characters**: 1,055
- **Last Modified**: 2025-11-19T02:13:24.770588
- **Extension**: `.ts`

## Original Source

```typescript
import { UploadFormSchemaType } from '@/components/file-upload-dialog';
import { useSetModalState } from '@/hooks/common-hooks';
import { useUploadFile } from '@/hooks/use-file-request';
import { useCallback } from 'react';
import { useGetFolderId } from './hooks';

export const useHandleUploadFile = () => {
  const {
    visible: fileUploadVisible,
    hideModal: hideFileUploadModal,
    showModal: showFileUploadModal,
  } = useSetModalState();
  const { uploadFile, loading } = useUploadFile();
  const id = useGetFolderId();

  const onFileUploadOk = useCallback(
    async ({ fileList }: UploadFormSchemaType): Promise<number | undefined> => {
      if (fileList.length > 0) {
        const ret: number = await uploadFile({ fileList, parentId: id });
        if (ret === 0) {
          hideFileUploadModal();
        }
        return ret;
      }
    },
    [uploadFile, hideFileUploadModal, id],
  );

  return {
    fileUploadLoading: loading,
    onFileUploadOk,
    fileUploadVisible,
    hideFileUploadModal,
    showFileUploadModal,
  };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/files/use-upload-file.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useHandleUploadFile
**Imports** (5): @/components/file-upload-dialog, @/hooks/common-hooks, @/hooks/use-file-request, react, ./hooks

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./hooks`
- `@/components/file-upload-dialog`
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

- Potential test files: `web/src/pages/files/use-upload-file.ts`, `web/src/pages/files/use-upload-file.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [use-upload-file.ts_kw.md](./use-upload-file.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.683057*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
