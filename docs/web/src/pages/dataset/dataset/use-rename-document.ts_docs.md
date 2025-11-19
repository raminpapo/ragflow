# Documentation: use-rename-document.ts

**Path**: `web/src/pages/dataset/dataset/use-rename-document.ts`  
**Lines**: 50  
**Size**: 1231 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useSetModalState } from '@/hooks/common-hooks';
import { useSaveDocumentName } from '@/hooks/use-document-request';
import { IDocumentInfo } from '@/interfaces/database/document';
import { useCallback, useState } from 'react';

export const useRenameDocument = () => {
  const { saveName, loading } = useSaveDocumentName();
  const [record, setRecord] = useState<IDocumentInfo>();

  const {
    visible: renameVisible,
    hideModal: hideRenameModal,
    showModal: showRenameModal,
  } = useSetModalState();

  const onRenameOk = useCallback(
    async (name: string) => {
      if (record?.id) {
        const ret = await saveName({ documentId: record.id, name });
        if (ret === 0) {
          hideRenameModal();
        }
      }
    },
    [record?.id, saveName, hideRenameModal],
  );

  const handleShow = useCallback(
    (row: IDocumentInfo) => {
      setRecord(row);
      showRenameModal();
    },
    [showRenameModal],
  );

  return {
    renameLoading: loading,
    onRenameOk,
    renameVisible,
    hideRenameModal,
    showRenameModal: handleShow,
    initialName: record?.name,
  };
};

export type UseRenameDocumentShowType = Pick<
  ReturnType<typeof useRenameDocument>,
  'showRenameModal'
>;

```

## Overview

**Imports** (4 total):
```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useSaveDocumentName } from '@/hooks/use-document-request';
import { IDocumentInfo } from '@/interfaces/database/document';
import { useCallback, useState } from 'react';
```

**Type Definitions** (1): UseRenameDocumentShowType

**Functions/Constants** (4): useRenameDocument, onRenameOk, ret, handleShow


## Detailed Component Walkthrough

### `useRenameDocument`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/common-hooks, @/hooks/use-document-request, @/interfaces/database/document, react

**Related Files in `web/src/pages/dataset/dataset/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-rename-document.ts`, `use-rename-document_test.ts`