# File Documentation: use-rename-dataset.ts

## File Metadata
- **Path**: `web/src/pages/datasets/use-rename-dataset.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,499 bytes (1.46 KB)
- **Lines**: 54
- **Words**: 101
- **Characters**: 1,499
- **Last Modified**: 2025-11-19T02:13:24.755588
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/datasets/use-rename-dataset.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useRenameDataset
**Imports** (5): @/hooks/common-hooks, @/hooks/use-knowledge-request, @/interfaces/database/knowledge, lodash, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/common-hooks`
- `@/hooks/use-knowledge-request`
- `@/interfaces/database/knowledge`
- `lodash`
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

- Potential test files: `web/src/pages/datasets/use-rename-dataset.ts`, `web/src/pages/datasets/use-rename-dataset.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [use-rename-dataset.ts_kw.md](./use-rename-dataset.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.542525*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
