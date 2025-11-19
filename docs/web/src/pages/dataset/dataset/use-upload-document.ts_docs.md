# File Documentation: use-upload-document.ts

## File Metadata
- **Path**: `web/src/pages/dataset/dataset/use-upload-document.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,819 bytes (1.78 KB)
- **Lines**: 59
- **Words**: 144
- **Characters**: 1,819
- **Last Modified**: 2025-11-19T02:13:24.747588
- **Extension**: `.ts`

## Original Source

```typescript
import { UploadFormSchemaType } from '@/components/file-upload-dialog';
import { useSetModalState } from '@/hooks/common-hooks';
import {
  useRunDocument,
  useUploadNextDocument,
} from '@/hooks/use-document-request';
import { getUnSupportedFilesCount } from '@/utils/document-util';
import { useCallback } from 'react';

export const useHandleUploadDocument = () => {
  const {
    visible: documentUploadVisible,
    hideModal: hideDocumentUploadModal,
    showModal: showDocumentUploadModal,
  } = useSetModalState();
  const { uploadDocument, loading } = useUploadNextDocument();
  const { runDocumentByIds } = useRunDocument();

  const onDocumentUploadOk = useCallback(
    async ({ fileList, parseOnCreation }: UploadFormSchemaType) => {
      if (fileList.length > 0) {
        const ret = await uploadDocument(fileList);
        if (typeof ret?.message !== 'string') {
          return;
        }

        if (ret.code === 0 && parseOnCreation) {
          runDocumentByIds({
            documentIds: ret.data.map((x) => x.id),
            run: 1,
            shouldDelete: false,
          });
        }

        const count = getUnSupportedFilesCount(ret?.message);
        /// 500 error code indicates that some file types are not supported
        let code = ret?.code;
        if (
          ret?.code === 0 ||
          (ret?.code === 500 && count !== fileList.length) // Some files were not uploaded successfully, but some were uploaded successfully.
        ) {
          code = 0;
          hideDocumentUploadModal();
        }
        return code;
      }
    },
    [uploadDocument, runDocumentByIds, hideDocumentUploadModal],
  );

  return {
    documentUploadLoading: loading,
    onDocumentUploadOk,
    documentUploadVisible,
    hideDocumentUploadModal,
    showDocumentUploadModal,
  };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataset/dataset/use-upload-document.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useHandleUploadDocument
**Imports** (4): @/components/file-upload-dialog, @/hooks/common-hooks, @/utils/document-util, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/file-upload-dialog`
- `@/hooks/common-hooks`
- `@/utils/document-util`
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

- Potential test files: `web/src/pages/dataset/dataset/use-upload-document.ts`, `web/src/pages/dataset/dataset/use-upload-document.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [use-upload-document.ts_kw.md](./use-upload-document.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.462151*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
