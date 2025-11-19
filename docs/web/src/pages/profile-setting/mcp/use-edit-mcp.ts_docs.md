# Documentation: use-edit-mcp.ts

**Path**: `web/src/pages/profile-setting/mcp/use-edit-mcp.ts`  
**Lines**: 54  
**Size**: 1267 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (3 total):
```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import {
import { useCallback, useState } from 'react';
```

**Type Definitions** (1): UseEditMcpReturnType

**Functions/Constants** (3): useEditMcp, handleShowModal, handleOk


## Detailed Component Walkthrough

### `useEditMcp`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/common-hooks, react

**Related Files in `web/src/pages/profile-setting/mcp/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-edit-mcp.ts`, `use-edit-mcp_test.ts`