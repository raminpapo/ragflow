# File Documentation: use-upload-file.ts

## File Metadata
- **Path**: `web/src/pages/next-chats/hooks/use-upload-file.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,629 bytes (1.59 KB)
- **Lines**: 62
- **Words**: 140
- **Characters**: 1,629
- **Last Modified**: 2025-11-19T02:13:24.788588
- **Extension**: `.ts`

## Original Source

```typescript
import { FileUploadProps } from '@/components/file-upload';
import { useUploadAndParseFile } from '@/hooks/use-chat-request';
import { useCallback, useState } from 'react';

export function useUploadFile() {
  const { uploadAndParseFile, loading, cancel } = useUploadAndParseFile();
  const [fileIds, setFileIds] = useState<string[]>([]);
  const [fileMap, setFileMap] = useState<Map<File, string>>(new Map());

  type FileUploadParameters = Parameters<
    NonNullable<FileUploadProps['onUpload']>
  >;

  const handleUploadFile = useCallback(
    async (
      files: FileUploadParameters[0],
      options: FileUploadParameters[1],
      conversationId?: string,
    ) => {
      if (Array.isArray(files) && files.length) {
        const file = files[0];
        const ret = await uploadAndParseFile({ file, options, conversationId });
        if (ret?.code === 0 && Array.isArray(ret?.data)) {
          setFileIds((list) => [...list, ...ret.data]);
          setFileMap((map) => {
            map.set(files[0], ret.data[0]);
            return map;
          });
        }
      }
    },
    [uploadAndParseFile],
  );

  const clearFileIds = useCallback(() => {
    setFileIds([]);
    setFileMap(new Map());
  }, []);

  const removeFile = useCallback(
    (file: File) => {
      if (loading) {
        cancel();
        return;
      }
      const id = fileMap.get(file);
      if (id) {
        setFileIds((list) => list.filter((item) => item !== id));
      }
    },
    [cancel, fileMap, loading],
  );

  return {
    handleUploadFile,
    clearFileIds,
    fileIds,
    isUploading: loading,
    removeFile,
  };
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/next-chats/hooks/use-upload-file.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useUploadFile
**Imports** (3): @/components/file-upload, @/hooks/use-chat-request, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/file-upload`
- `@/hooks/use-chat-request`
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

- Potential test files: `web/src/pages/next-chats/hooks/use-upload-file.ts`, `web/src/pages/next-chats/hooks/use-upload-file.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [use-upload-file.ts_kw.md](./use-upload-file.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.854647*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
