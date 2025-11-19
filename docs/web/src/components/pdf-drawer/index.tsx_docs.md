# Documentation: index.tsx

**Path**: `web/src/components/pdf-drawer/index.tsx`  
**Lines**: 39  
**Size**: 871 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (5 total):
```typescript
import { IModalProps } from '@/interfaces/common';
import { IReferenceChunk } from '@/interfaces/database/chat';
import { IChunk } from '@/interfaces/database/knowledge';
import { Drawer } from 'antd';
import DocumentPreviewer from '../pdf-previewer';
```

**Interfaces** (1): IProps

**Functions/Constants** (1): PdfDrawer


## Detailed Component Walkthrough

### `PdfDrawer`
**Type**: Function/Component
**Parameters**: `{
  visible = false,
  hideModal,
  documentId,
  chunk,
  width = '50vw',
  height,
}: IProps`


## Dependencies and Relationships

**External Dependencies** (4): @/interfaces/common, @/interfaces/database/chat, @/interfaces/database/knowledge, antd
**Relative Imports** (1): ../pdf-previewer

**Related Files in `web/src/components/pdf-drawer/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`