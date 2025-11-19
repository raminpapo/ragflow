# Documentation: use-create-empty-document.ts

**Path**: `web/src/pages/dataset/dataset/use-create-empty-document.ts`  
**Lines**: 32  
**Size**: 740 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useSetModalState } from '@/hooks/common-hooks';
import { useCreateDocument } from '@/hooks/use-document-request';
import { useCallback } from 'react';

export const useCreateEmptyDocument = () => {
  const { createDocument, loading } = useCreateDocument();

  const {
    visible: createVisible,
    hideModal: hideCreateModal,
    showModal: showCreateModal,
  } = useSetModalState();

  const onCreateOk = useCallback(
    async (name: string) => {
      const ret = await createDocument(name);
      if (ret === 0) {
        hideCreateModal();
      }
    },
    [hideCreateModal, createDocument],
  );

  return {
    createLoading: loading,
    onCreateOk,
    createVisible,
    hideCreateModal,
    showCreateModal,
  };
};

```

## Overview

**Imports** (3 total):
```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useCreateDocument } from '@/hooks/use-document-request';
import { useCallback } from 'react';
```

**Functions/Constants** (3): useCreateEmptyDocument, onCreateOk, ret


## Detailed Component Walkthrough

### `useCreateEmptyDocument`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/common-hooks, @/hooks/use-document-request, react

**Related Files in `web/src/pages/dataset/dataset/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-create-empty-document.ts`, `use-create-empty-document_test.ts`