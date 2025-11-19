# File Documentation: use-edit-mcp.ts

## File Metadata
- **Path**: `web/src/pages/profile-setting/mcp/use-edit-mcp.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,267 bytes (1.24 KB)
- **Lines**: 54
- **Words**: 99
- **Characters**: 1,267
- **Last Modified**: 2025-11-19T02:13:24.801588
- **Extension**: `.ts`

## Original Source

```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import {
  useCreateMcpServer,
  useUpdateMcpServer,
} from '@/hooks/use-mcp-request';
import { useCallback, useState } from 'react';

export const useEditMcp = () => {
  const {
    visible: editVisible,
    hideModal: hideEditModal,
    showModal: showEditModal,
  } = useSetModalState();
  const { createMcpServer, loading } = useCreateMcpServer();
  const [id, setId] = useState('');

  const { updateMcpServer, loading: updateLoading } = useUpdateMcpServer();

  const handleShowModal = useCallback(
    (id: string) => () => {
      setId(id);
      showEditModal();
    },
    [setId, showEditModal],
  );

  const handleOk = useCallback(
    async (values: any) => {
      let code;
      if (id) {
        code = await updateMcpServer({ ...values, mcp_id: id });
      } else {
        code = await createMcpServer(values);
      }
      if (code === 0) {
        hideEditModal();
      }
    },
    [createMcpServer, hideEditModal, id, updateMcpServer],
  );

  return {
    editVisible,
    hideEditModal,
    showEditModal: handleShowModal,
    loading: loading || updateLoading,
    createMcpServer,
    handleOk,
    id,
  };
};

export type UseEditMcpReturnType = ReturnType<typeof useEditMcp>;

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/profile-setting/mcp/use-edit-mcp.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): useEditMcp, type
**Imports** (2): @/hooks/common-hooks, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/common-hooks`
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

- Potential test files: `web/src/pages/profile-setting/mcp/use-edit-mcp.ts`, `web/src/pages/profile-setting/mcp/use-edit-mcp.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [use-edit-mcp.ts_kw.md](./use-edit-mcp.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.991892*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
