# Documentation: index.tsx

**Path**: `web/src/pages/next-search/document-preview-modal/index.tsx`  
**Lines**: 68  
**Size**: 2110 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { FileIcon } from '@/components/icon-font';
import { Modal } from '@/components/ui/modal/modal';
import {
  useGetChunkHighlights,
  useGetDocumentUrl,
} from '@/hooks/document-hooks';
import { IModalProps } from '@/interfaces/common';
import { IReferenceChunk } from '@/interfaces/database/chat';
import { IChunk } from '@/interfaces/database/knowledge';
import DocumentPreview from '@/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview';
import { useEffect, useState } from 'react';

interface IProps extends IModalProps<any> {
  documentId: string;
  chunk: IChunk &
    IReferenceChunk & { docnm_kwd: string; document_name: string };
}
function getFileExtensionRegex(filename: string): string {
  const match = filename.match(/\.([^.]+)$/);
  return match ? match[1].toLowerCase() : '';
}
const PdfDrawer = ({
  visible = false,
  hideModal,
  documentId,
  chunk,
}: IProps) => {
  const getDocumentUrl = useGetDocumentUrl(documentId);
  const { highlights, setWidthAndHeight } = useGetChunkHighlights(chunk);
  // const ref = useRef<(highlight: IHighlight) => void>(() => {});
  // const [loaded, setLoaded] = useState(false);
  const url = getDocumentUrl();

  const [fileType, setFileType] = useState('');

  useEffect(() => {
    if (chunk.docnm_kwd || chunk.document_name) {
      const type = getFileExtensionRegex(
        chunk.docnm_kwd || chunk.document_name,
      );
      setFileType(type);
    }
  }, [chunk.docnm_kwd, chunk.document_name]);
  return (
    <Modal
      title={
        <div className="flex items-center gap-2">
          <FileIcon name={chunk.docnm_kwd || chunk.document_name}></FileIcon>
          {chunk.docnm_kwd || chunk.document_name}
        </div>
      }
      onCancel={hideModal}
      open={visible}
      showfooter={false}
    >
      <DocumentPreview
        className={'!h-[calc(100dvh-300px)] overflow-auto'}
        fileType={fileType}
        highlights={highlights}
        setWidthAndHeight={setWidthAndHeight}
        url={url}
      ></DocumentPreview>
    </Modal>
  );
};

export default PdfDrawer;

```

## Overview

**Imports** (8 total):
```typescript
import { FileIcon } from '@/components/icon-font';
import { Modal } from '@/components/ui/modal/modal';
import {
import { IModalProps } from '@/interfaces/common';
import { IReferenceChunk } from '@/interfaces/database/chat';
import { IChunk } from '@/interfaces/database/knowledge';
import DocumentPreview from '@/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview';
import { useEffect, useState } from 'react';
```

**Interfaces** (1): IProps

**Functions/Constants** (7): getFileExtensionRegex, match, PdfDrawer, getDocumentUrl, ref, url, type


## Detailed Component Walkthrough

### `getFileExtensionRegex`
**Type**: Function/Component
**Parameters**: `filename: string`

### `PdfDrawer`
**Type**: Function/Component
**Parameters**: `{
  visible = false,
  hideModal,
  documentId,
  chunk,
}: IProps`


## Dependencies and Relationships

**External Dependencies** (7): @/components/icon-font, @/components/ui/modal/modal, @/interfaces/common, @/interfaces/database/chat, @/interfaces/database/knowledge, @/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview, react

**Related Files in `web/src/pages/next-search/document-preview-modal/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`