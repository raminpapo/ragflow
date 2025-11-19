# File Documentation: use-bulk-operate-mcp.tsx

## File Metadata
- **Path**: `web/src/pages/profile-setting/mcp/use-bulk-operate-mcp.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,596 bytes (1.56 KB)
- **Lines**: 57
- **Words**: 131
- **Characters**: 1,596
- **Last Modified**: 2025-11-19T02:13:24.801588
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/profile-setting/mcp/use-bulk-operate-mcp.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): useBulkOperateMCP, type
**Imports** (6): @/hooks/use-mcp-request, @/interfaces/database/mcp, lucide-react, react, react-i18next, ./use-export-mcp

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./use-export-mcp`
- `@/hooks/use-mcp-request`
- `@/interfaces/database/mcp`
- `lucide-react`
- `react-i18next`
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

- Potential test files: `web/src/pages/profile-setting/mcp/use-bulk-operate-mcp.tsx`, `web/src/pages/profile-setting/mcp/use-bulk-operate-mcp.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [use-bulk-operate-mcp.tsx_kw.md](./use-bulk-operate-mcp.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.988463*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
