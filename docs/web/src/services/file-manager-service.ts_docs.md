# File Documentation: file-manager-service.ts

## File Metadata
- **Path**: `web/src/services/file-manager-service.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,403 bytes (1.37 KB)
- **Lines**: 76
- **Words**: 118
- **Characters**: 1,403
- **Last Modified**: 2025-11-19T02:13:24.839589
- **Extension**: `.ts`

## Original Source

```typescript
import api from '@/utils/api';
import registerServer from '@/utils/register-server';
import request from '@/utils/request';

const {
  listFile,
  removeFile,
  uploadFile,
  renameFile,
  getAllParentFolder,
  createFolder,
  connectFileToKnowledge,
  get_document_file,
  getFile,
  moveFile,
  get_document_file_download,
} = api;

const methods = {
  listFile: {
    url: listFile,
    method: 'get',
  },
  removeFile: {
    url: removeFile,
    method: 'post',
  },
  uploadFile: {
    url: uploadFile,
    method: 'post',
  },
  renameFile: {
    url: renameFile,
    method: 'post',
  },
  getAllParentFolder: {
    url: getAllParentFolder,
    method: 'get',
  },
  createFolder: {
    url: createFolder,
    method: 'post',
  },
  connectFileToKnowledge: {
    url: connectFileToKnowledge,
    method: 'post',
  },
  getFile: {
    url: getFile,
    method: 'get',
    responseType: 'blob',
  },
  getDocumentFile: {
    url: get_document_file,
    method: 'get',
    responseType: 'blob',
  },
  moveFile: {
    url: moveFile,
    method: 'post',
  },
} as const;

const fileManagerService = registerServer<keyof typeof methods>(
  methods,
  request,
);

export const downloadFile = (data: { docId: string; ext: string }) => {
  return request.get(get_document_file_download(data.docId), {
    params: { ext: data.ext },
    responseType: 'blob',
  });
};
export default fileManagerService;

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/services/file-manager-service.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): downloadFile, fileManagerService
**Imports** (3): @/utils/api, @/utils/register-server, @/utils/request

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/utils/api`
- `@/utils/register-server`
- `@/utils/request`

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

- Potential test files: `web/src/services/file-manager-service.ts`, `web/src/services/file-manager-service.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [file-manager-service.ts_kw.md](./file-manager-service.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.327994*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
