# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/next-search/document-preview-modal/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,110 bytes (2.06 KB)
- **Lines**: 68
- **Words**: 188
- **Characters**: 2,110
- **Last Modified**: 2025-11-19T02:13:24.790588
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/next-search/document-preview-modal/index.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): PdfDrawer
**Imports** (7): @/components/icon-font, @/components/ui/modal/modal, @/interfaces/common, @/interfaces/database/chat, @/interfaces/database/knowledge, @/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview, react

## Detailed Component Breakdown

### Component/Function: `PdfDrawer`


## Dependencies & Imports

- `@/components/icon-font`
- `@/components/ui/modal/modal`
- `@/interfaces/common`
- `@/interfaces/database/chat`
- `@/interfaces/database/knowledge`
- `@/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview`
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

- Potential test files: `web/src/pages/next-search/document-preview-modal/index.tsx`, `web/src/pages/next-search/document-preview-modal/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.874818*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
