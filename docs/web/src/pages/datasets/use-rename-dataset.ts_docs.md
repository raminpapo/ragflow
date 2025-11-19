# Documentation: use-rename-dataset.ts

**Path**: `web/src/pages/datasets/use-rename-dataset.ts`  
**Lines**: 54  
**Size**: 1499 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useSetModalState } from '@/hooks/common-hooks';
import { useUpdateKnowledge } from '@/hooks/use-knowledge-request';
import { IKnowledge } from '@/interfaces/database/knowledge';
import { omit } from 'lodash';
import { useCallback, useState } from 'react';

export const useRenameDataset = () => {
  const [dataset, setDataset] = useState<IKnowledge>({} as IKnowledge);
  const {
    visible: datasetRenameVisible,
    hideModal: hideDatasetRenameModal,
    showModal: showDatasetRenameModal,
  } = useSetModalState();
  const { saveKnowledgeConfiguration, loading } = useUpdateKnowledge(true);

  const onDatasetRenameOk = useCallback(
    async (name: string) => {
      const ret = await saveKnowledgeConfiguration({
        ...omit(dataset, [
          'id',
          'update_time',
          'nickname',
          'tenant_avatar',
          'tenant_id',
        ]),
        kb_id: dataset.id,
        name,
      });

      if (ret.code === 0) {
        hideDatasetRenameModal();
      }
    },
    [saveKnowledgeConfiguration, dataset, hideDatasetRenameModal],
  );

  const handleShowDatasetRenameModal = useCallback(
    async (record: IKnowledge) => {
      setDataset(record);
      showDatasetRenameModal();
    },
    [showDatasetRenameModal],
  );

  return {
    datasetRenameLoading: loading,
    initialDatasetName: dataset?.name,
    onDatasetRenameOk,
    datasetRenameVisible,
    hideDatasetRenameModal,
    showDatasetRenameModal: handleShowDatasetRenameModal,
  };
};

```

## Overview

**Imports** (5 total):
```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useUpdateKnowledge } from '@/hooks/use-knowledge-request';
import { IKnowledge } from '@/interfaces/database/knowledge';
import { omit } from 'lodash';
import { useCallback, useState } from 'react';
```

**Functions/Constants** (4): useRenameDataset, onDatasetRenameOk, ret, handleShowDatasetRenameModal


## Detailed Component Walkthrough

### `useRenameDataset`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (5): @/hooks/common-hooks, @/hooks/use-knowledge-request, @/interfaces/database/knowledge, lodash, react

**Related Files in `web/src/pages/datasets/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-rename-dataset.ts`, `use-rename-dataset_test.ts`