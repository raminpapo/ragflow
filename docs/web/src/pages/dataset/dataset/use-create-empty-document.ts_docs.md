# File Documentation: use-create-empty-document.ts

## File Metadata
- **Path**: `web/src/pages/dataset/dataset/use-create-empty-document.ts`
- **Type**: TypeScript Source Code
- **Size**: 740 bytes (0.72 KB)
- **Lines**: 32
- **Words**: 56
- **Characters**: 740
- **Last Modified**: 2025-11-19T02:13:24.746588
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataset/dataset/use-create-empty-document.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useCreateEmptyDocument
**Imports** (3): @/hooks/common-hooks, @/hooks/use-document-request, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/common-hooks`
- `@/hooks/use-document-request`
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

- Potential test files: `web/src/pages/dataset/dataset/use-create-empty-document.ts`, `web/src/pages/dataset/dataset/use-create-empty-document.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [use-create-empty-document.ts_kw.md](./use-create-empty-document.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.441379*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
