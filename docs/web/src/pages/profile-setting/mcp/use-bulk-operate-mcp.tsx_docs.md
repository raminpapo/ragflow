# Documentation: use-bulk-operate-mcp.tsx

**Path**: `web/src/pages/profile-setting/mcp/use-bulk-operate-mcp.tsx`  
**Lines**: 57  
**Size**: 1596 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { useDeleteMcpServer } from '@/hooks/use-mcp-request';
import { IMcpServer } from '@/interfaces/database/mcp';
import { Trash2, Upload } from 'lucide-react';
import { useCallback, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { useExportMcp } from './use-export-mcp';

export function useBulkOperateMCP(mcpList: IMcpServer[]) {
  const { t } = useTranslation();
  const [selectedList, setSelectedList] = useState<Array<string>>([]);
  const { deleteMcpServer } = useDeleteMcpServer();
  const { handleExportMcpJson } = useExportMcp();

  const handleDelete = useCallback(() => {
    deleteMcpServer(selectedList);
  }, [deleteMcpServer, selectedList]);

  const handleSelectChange = useCallback((id: string, checked: boolean) => {
    setSelectedList((list) => {
      return checked ? [...list, id] : list.filter((item) => item !== id);
    });
  }, []);

  const handleSelectAll = useCallback(
    (checked: boolean) => {
      setSelectedList(() => (checked ? mcpList.map((item) => item.id) : []));
    },
    [mcpList],
  );

  const list = [
    {
      id: 'export',
      label: t('mcp.export'),
      icon: <Upload />,
      onClick: handleExportMcpJson(selectedList),
    },
    {
      id: 'delete',
      label: t('common.delete'),
      icon: <Trash2 />,
      onClick: handleDelete,
    },
  ];

  return {
    list,
    selectedList,
    handleSelectChange,
    handleDelete,
    handleExportMcp: handleExportMcpJson(selectedList),
    handleSelectAll,
  };
}

export type UseBulkOperateMCPReturnType = ReturnType<typeof useBulkOperateMCP>;

```

## Overview

**Imports** (6 total):
```typescript
import { useDeleteMcpServer } from '@/hooks/use-mcp-request';
import { IMcpServer } from '@/interfaces/database/mcp';
import { Trash2, Upload } from 'lucide-react';
import { useCallback, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { useExportMcp } from './use-export-mcp';
```

**Type Definitions** (1): UseBulkOperateMCPReturnType

**Functions/Constants** (5): useBulkOperateMCP, handleDelete, handleSelectChange, handleSelectAll, list


## Detailed Component Walkthrough

### `useBulkOperateMCP`
**Type**: Function/Component
**Parameters**: `mcpList: IMcpServer[]`


## Dependencies and Relationships

**External Dependencies** (5): @/hooks/use-mcp-request, @/interfaces/database/mcp, lucide-react, react, react-i18next
**Relative Imports** (1): ./use-export-mcp

**Related Files in `web/src/pages/profile-setting/mcp/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-bulk-operate-mcp.tsx`, `use-bulk-operate-mcp_test.tsx`