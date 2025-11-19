# File Documentation: use-save-meta.ts

## File Metadata
- **Path**: `web/src/pages/dataset/dataset/use-save-meta.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,276 bytes (1.25 KB)
- **Lines**: 51
- **Words**: 95
- **Characters**: 1,276
- **Last Modified**: 2025-11-19T02:13:24.747588
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataset/dataset/use-save-meta.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): useSaveMeta, type
**Imports** (4): @/hooks/common-hooks, @/hooks/use-document-request, @/interfaces/database/document, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/common-hooks`
- `@/hooks/use-document-request`
- `@/interfaces/database/document`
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

- Potential test files: `web/src/pages/dataset/dataset/use-save-meta.ts`, `web/src/pages/dataset/dataset/use-save-meta.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [use-save-meta.ts_kw.md](./use-save-meta.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.455727*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
