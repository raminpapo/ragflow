# Documentation: use-run-document.ts

**Path**: `web/src/pages/dataset/dataset/use-run-document.ts`  
**Lines**: 35  
**Size**: 840 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useRunDocument } from '@/hooks/use-document-request';
import { useState } from 'react';

export const useHandleRunDocumentByIds = (id: string) => {
  const { runDocumentByIds, loading } = useRunDocument();
  const [currentId, setCurrentId] = useState<string>('');
  const isLoading = loading && currentId !== '' && currentId === id;

  const handleRunDocumentByIds = async (
    documentId: string,
    isRunning: boolean,
    shouldDelete: boolean = false,
  ) => {
    if (isLoading) {
      return;
    }
    setCurrentId(documentId);
    try {
      await runDocumentByIds({
        documentIds: [documentId],
        run: isRunning ? 2 : 1,
        shouldDelete,
      });
      setCurrentId('');
    } catch (error) {
      setCurrentId('');
    }
  };

  return {
    handleRunDocumentByIds,
    loading: isLoading,
  };
};

```

## Overview

**Imports** (2 total):
```typescript
import { useRunDocument } from '@/hooks/use-document-request';
import { useState } from 'react';
```

**Functions/Constants** (3): useHandleRunDocumentByIds, isLoading, handleRunDocumentByIds


## Detailed Component Walkthrough

### `useHandleRunDocumentByIds`
**Type**: Function/Component
**Parameters**: `id: string`


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/use-document-request, react

**Related Files in `web/src/pages/dataset/dataset/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-run-document.ts`, `use-run-document_test.ts`