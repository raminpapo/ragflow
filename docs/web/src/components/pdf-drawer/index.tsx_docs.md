# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/components/pdf-drawer/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 871 bytes (0.85 KB)
- **Lines**: 39
- **Words**: 79
- **Characters**: 871
- **Last Modified**: 2025-11-19T02:13:24.455584
- **Extension**: `.tsx`

## Original Source

```tsx
import { IModalProps } from '@/interfaces/common';
import { IReferenceChunk } from '@/interfaces/database/chat';
import { IChunk } from '@/interfaces/database/knowledge';
import { Drawer } from 'antd';
import DocumentPreviewer from '../pdf-previewer';

interface IProps extends IModalProps<any> {
  documentId: string;
  chunk: IChunk | IReferenceChunk;
  width?: string | number;
  height?: string | number;
}

export const PdfDrawer = ({
  visible = false,
  hideModal,
  documentId,
  chunk,
  width = '50vw',
  height,
}: IProps) => {
  return (
    <Drawer
      title="Document Previewer"
      onClose={hideModal}
      open={visible}
      width={width}
      height={height}
    >
      <DocumentPreviewer
        documentId={documentId}
        chunk={chunk}
        visible={visible}
      ></DocumentPreviewer>
    </Drawer>
  );
};

export default PdfDrawer;
```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/pdf-drawer/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): PdfDrawer, PdfDrawer
**Imports** (5): @/interfaces/common, @/interfaces/database/chat, @/interfaces/database/knowledge, antd, ../pdf-previewer

## Detailed Component Breakdown

### Component/Function: `PdfDrawer`


## Dependencies & Imports

- `../pdf-previewer`
- `@/interfaces/common`
- `@/interfaces/database/chat`
- `@/interfaces/database/knowledge`
- `antd`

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

- Potential test files: `web/src/components/pdf-drawer/index.tsx`, `web/src/components/pdf-drawer/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.430958*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
