# Documentation: document-util.ts

**Path**: `web/src/utils/document-util.ts`  
**Lines**: 64  
**Size**: 1838 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { Images, SupportedPreviewDocumentTypes } from '@/constants/common';
import { IReferenceChunk } from '@/interfaces/database/chat';
import { IChunk } from '@/interfaces/database/knowledge';
import { UploadFile } from 'antd';
import { get } from 'lodash';
import { v4 as uuid } from 'uuid';

export const buildChunkHighlights = (
  selectedChunk: IChunk | IReferenceChunk,
  size: { width: number; height: number },
) => {
  return Array.isArray(selectedChunk?.positions) &&
    selectedChunk.positions.every((x) => Array.isArray(x))
    ? selectedChunk?.positions?.map((x) => {
        const boundingRect = {
          width: size.width,
          height: size.height,
          x1: x[1],
          x2: x[2],
          y1: x[3],
          y2: x[4],
        };
        return {
          id: uuid(),
          comment: {
            text: '',
            emoji: '',
          },
          content: {
            text:
              get(selectedChunk, 'content_with_weight') ||
              get(selectedChunk, 'content', ''),
          },
          position: {
            boundingRect: boundingRect,
            rects: [boundingRect],
            pageNumber: x[0],
          },
        };
      })
    : [];
};

export const isFileUploadDone = (file: UploadFile) => file.status === 'done';

export const getExtension = (name: string) =>
  name?.slice(name.lastIndexOf('.') + 1).toLowerCase() ?? '';

export const isPdf = (name: string) => {
  return getExtension(name) === 'pdf';
};

export const getUnSupportedFilesCount = (message: string) => {
  return message.split('\n').length;
};

export const isSupportedPreviewDocumentType = (fileExtension: string) => {
  return SupportedPreviewDocumentTypes.includes(fileExtension);
};

export const isImage = (image: string) => {
  return [...Images, 'svg'].some((x) => x === image);
};

```

## Overview

**Imports** (6 total):
```typescript
import { Images, SupportedPreviewDocumentTypes } from '@/constants/common';
import { IReferenceChunk } from '@/interfaces/database/chat';
import { IChunk } from '@/interfaces/database/knowledge';
import { UploadFile } from 'antd';
import { get } from 'lodash';
import { v4 as uuid } from 'uuid';
```

**Functions/Constants** (8): buildChunkHighlights, boundingRect, isFileUploadDone, getExtension, isPdf, getUnSupportedFilesCount, isSupportedPreviewDocumentType, isImage


## Detailed Component Walkthrough

### `buildChunkHighlights`
**Type**: Function/Component
**Parameters**: `
  selectedChunk: IChunk | IReferenceChunk,
  size: { width: number; height: number },
`

### `isFileUploadDone`
**Type**: Function/Component
**Parameters**: `file: UploadFile`

### `getExtension`
**Type**: Function/Component
**Parameters**: `name: string`

### `isPdf`
**Type**: Function/Component
**Parameters**: `name: string`

### `getUnSupportedFilesCount`
**Type**: Function/Component
**Parameters**: `message: string`

### `isSupportedPreviewDocumentType`
**Type**: Function/Component
**Parameters**: `fileExtension: string`

### `isImage`
**Type**: Function/Component
**Parameters**: `image: string`


## Dependencies and Relationships

**External Dependencies** (6): @/constants/common, @/interfaces/database/chat, @/interfaces/database/knowledge, antd, lodash, uuid

**Related Files in `web/src/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_document-util.ts`, `document-util_test.ts`