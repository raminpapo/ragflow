# Documentation: use-delete-file.ts

**Path**: `web/src/pages/files/use-delete-file.ts`  
**Lines**: 20  
**Size**: 515 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useDeleteFile } from '@/hooks/use-file-request';
import { useCallback } from 'react';
import { useGetFolderId } from './hooks';

export const useHandleDeleteFile = () => {
  const { deleteFile: removeDocument } = useDeleteFile();
  const parentId = useGetFolderId();

  const handleRemoveFile = useCallback(
    async (fileIds: string[]) => {
      const code = await removeDocument({ fileIds, parentId });

      return code;
    },
    [parentId, removeDocument],
  );

  return { handleRemoveFile };
};

```

## Overview

**Imports** (3 total):
```typescript
import { useDeleteFile } from '@/hooks/use-file-request';
import { useCallback } from 'react';
import { useGetFolderId } from './hooks';
```

**Functions/Constants** (4): useHandleDeleteFile, parentId, handleRemoveFile, code


## Detailed Component Walkthrough

### `useHandleDeleteFile`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/use-file-request, react
**Relative Imports** (1): ./hooks

**Related Files in `web/src/pages/files/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-delete-file.ts`, `use-delete-file_test.ts`