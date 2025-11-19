# Documentation: use-upload-file.ts

**Path**: `web/src/pages/next-chats/hooks/use-upload-file.ts`  
**Lines**: 62  
**Size**: 1629 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (3 total):
```typescript
import { FileUploadProps } from '@/components/file-upload';
import { useUploadAndParseFile } from '@/hooks/use-chat-request';
import { useCallback, useState } from 'react';
```

**Type Definitions** (1): FileUploadParameters

**Functions/Constants** (7): useUploadFile, handleUploadFile, file, ret, clearFileIds, removeFile, id


## Detailed Component Walkthrough

### `useUploadFile`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/components/file-upload, @/hooks/use-chat-request, react

**Related Files in `web/src/pages/next-chats/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-upload-file.ts`, `use-upload-file_test.ts`