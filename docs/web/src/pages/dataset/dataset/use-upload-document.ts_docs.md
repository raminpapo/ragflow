# Documentation: use-upload-document.ts

**Path**: `web/src/pages/dataset/dataset/use-upload-document.ts`  
**Lines**: 59  
**Size**: 1819 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (5 total):
```typescript
import { UploadFormSchemaType } from '@/components/file-upload-dialog';
import { useSetModalState } from '@/hooks/common-hooks';
import {
import { getUnSupportedFilesCount } from '@/utils/document-util';
import { useCallback } from 'react';
```

**Functions/Constants** (4): useHandleUploadDocument, onDocumentUploadOk, ret, count


## Detailed Component Walkthrough

### `useHandleUploadDocument`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/components/file-upload-dialog, @/hooks/common-hooks, @/utils/document-util, react

**Related Files in `web/src/pages/dataset/dataset/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-upload-document.ts`, `use-upload-document_test.ts`