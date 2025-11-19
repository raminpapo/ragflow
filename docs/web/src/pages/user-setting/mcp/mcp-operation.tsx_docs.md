# File Documentation: mcp-operation.tsx

## File Metadata
- **Path**: `web/src/pages/user-setting/mcp/mcp-operation.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,683 bytes (1.64 KB)
- **Lines**: 43
- **Words**: 167
- **Characters**: 1,683
- **Last Modified**: 2025-11-19T02:13:24.817588
- **Extension**: `.tsx`

## Original Source

```tsx
import { ConfirmDeleteDialog } from '@/components/confirm-delete-dialog';
import { useDeleteMcpServer } from '@/hooks/use-mcp-request';
import { PenLine, Trash2, Upload } from 'lucide-react';
import { MouseEventHandler, useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { UseEditMcpReturnType } from './use-edit-mcp';
import { useExportMcp } from './use-export-mcp';

export function McpOperation({
  mcpId,
  showEditModal,
}: { mcpId: string } & Pick<UseEditMcpReturnType, 'showEditModal'>) {
  const { t } = useTranslation();
  const { deleteMcpServer } = useDeleteMcpServer();
  const { handleExportMcpJson } = useExportMcp();

  const handleDelete: MouseEventHandler<HTMLDivElement> = useCallback(() => {
    deleteMcpServer([mcpId]);
  }, [deleteMcpServer, mcpId]);

  return (
    <div className="hidden gap-1  group-hover:flex text-text-secondary">
      {/* <RAGFlowTooltip tooltip={t('mcp.export')}> */}
      <Upload
        className="size-5 cursor-pointer p-1 rounded-sm hover:text-text-primary hover:bg-bg-card"
        onClick={handleExportMcpJson([mcpId])}
      />
      {/* </RAGFlowTooltip>
      <RAGFlowTooltip tooltip={t('common.edit')}> */}
      <PenLine
        className="size-5 cursor-pointer p-1 rounded-sm hover:text-text-primary hover:bg-bg-card"
        onClick={showEditModal(mcpId)}
      />
      {/* </RAGFlowTooltip>
      <RAGFlowTooltip tooltip={t('common.delete')}> */}
      <ConfirmDeleteDialog onOk={handleDelete}>
        <Trash2 className="size-5 cursor-pointer p-1 rounded-sm hover:text-state-error hover:bg-state-error-5" />
      </ConfirmDeleteDialog>
      {/* </RAGFlowTooltip> */}
    </div>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/user-setting/mcp/mcp-operation.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): McpOperation
**Imports** (7): @/components/confirm-delete-dialog, @/hooks/use-mcp-request, lucide-react, react, react-i18next, ./use-edit-mcp, ./use-export-mcp

## Detailed Component Breakdown

### Component/Function: `McpOperation`


## Dependencies & Imports

- `./use-edit-mcp`
- `./use-export-mcp`
- `@/components/confirm-delete-dialog`
- `@/hooks/use-mcp-request`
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

- Potential test files: `web/src/pages/user-setting/mcp/mcp-operation.tsx`, `web/src/pages/user-setting/mcp/mcp-operation.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [mcp-operation.tsx_kw.md](./mcp-operation.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.142378*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
