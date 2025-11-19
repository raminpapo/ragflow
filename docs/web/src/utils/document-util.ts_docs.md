# File Documentation: document-util.ts

## File Metadata
- **Path**: `web/src/utils/document-util.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,838 bytes (1.79 KB)
- **Lines**: 64
- **Words**: 160
- **Characters**: 1,838
- **Last Modified**: 2025-11-19T02:13:24.855589
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/utils/document-util.ts`.

Contains 0 class(es) and approximately 7 function(s).

## Structure Analysis

**Exports** (7): buildChunkHighlights, isFileUploadDone, getExtension, isPdf, getUnSupportedFilesCount, isSupportedPreviewDocumentType, isImage
**Imports** (6): @/constants/common, @/interfaces/database/chat, @/interfaces/database/knowledge, antd, lodash, uuid

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/constants/common`
- `@/interfaces/database/chat`
- `@/interfaces/database/knowledge`
- `antd`
- `lodash`
- `uuid`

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

- Potential test files: `web/src/utils/document-util.ts`, `web/src/utils/document-util.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [document-util.ts_kw.md](./document-util.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.446697*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
