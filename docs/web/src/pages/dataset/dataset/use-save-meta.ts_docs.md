# Documentation: use-save-meta.ts

**Path**: `web/src/pages/dataset/dataset/use-save-meta.ts`  
**Lines**: 51  
**Size**: 1276 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useSetModalState } from '@/hooks/common-hooks';
import { useSetDocumentMeta } from '@/hooks/use-document-request';
import { IDocumentInfo } from '@/interfaces/database/document';
import { useCallback, useState } from 'react';

export const useSaveMeta = () => {
  const { setDocumentMeta, loading } = useSetDocumentMeta();
  const [record, setRecord] = useState<IDocumentInfo>({} as IDocumentInfo);

  const {
    visible: setMetaVisible,
    hideModal: hideSetMetaModal,
    showModal: showSetMetaModal,
  } = useSetModalState();

  const onSetMetaModalOk = useCallback(
    async (meta: string) => {
      const ret = await setDocumentMeta({
        documentId: record?.id,
        meta,
      });
      if (ret === 0) {
        hideSetMetaModal();
      }
    },
    [setDocumentMeta, record?.id, hideSetMetaModal],
  );

  const handleShowSetMetaModal = useCallback(
    (row: IDocumentInfo) => {
      setRecord(row);
      showSetMetaModal();
    },
    [showSetMetaModal],
  );

  return {
    setMetaLoading: loading,
    onSetMetaModalOk,
    setMetaVisible,
    hideSetMetaModal,
    showSetMetaModal: handleShowSetMetaModal,
    metaRecord: record,
  };
};

export type UseSaveMetaShowType = Pick<
  ReturnType<typeof useSaveMeta>,
  'showSetMetaModal'
>;

```

## Overview

**Imports** (4 total):
```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useSetDocumentMeta } from '@/hooks/use-document-request';
import { IDocumentInfo } from '@/interfaces/database/document';
import { useCallback, useState } from 'react';
```

**Type Definitions** (1): UseSaveMetaShowType

**Functions/Constants** (4): useSaveMeta, onSetMetaModalOk, ret, handleShowSetMetaModal


## Detailed Component Walkthrough

### `useSaveMeta`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/common-hooks, @/hooks/use-document-request, @/interfaces/database/document, react

**Related Files in `web/src/pages/dataset/dataset/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-save-meta.ts`, `use-save-meta_test.ts`