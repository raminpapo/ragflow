# Documentation: mcp-operation.tsx

**Path**: `web/src/pages/profile-setting/mcp/mcp-operation.tsx`  
**Lines**: 44  
**Size**: 1558 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { ConfirmDeleteDialog } from '@/components/confirm-delete-dialog';
import { RAGFlowTooltip } from '@/components/ui/tooltip';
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
    <div className="hidden gap-3  group-hover:flex text-text-secondary">
      <RAGFlowTooltip tooltip={t('mcp.export')}>
        <Upload
          className="size-3 cursor-pointer"
          onClick={handleExportMcpJson([mcpId])}
        />
      </RAGFlowTooltip>
      <RAGFlowTooltip tooltip={t('common.edit')}>
        <PenLine
          className="size-3 cursor-pointer"
          onClick={showEditModal(mcpId)}
        />
      </RAGFlowTooltip>
      <RAGFlowTooltip tooltip={t('common.delete')}>
        <ConfirmDeleteDialog onOk={handleDelete}>
          <Trash2 className="size-3 cursor-pointer" />
        </ConfirmDeleteDialog>
      </RAGFlowTooltip>
    </div>
  );
}

```

## Overview

**Imports** (8 total):
```typescript
import { ConfirmDeleteDialog } from '@/components/confirm-delete-dialog';
import { RAGFlowTooltip } from '@/components/ui/tooltip';
import { useDeleteMcpServer } from '@/hooks/use-mcp-request';
import { PenLine, Trash2, Upload } from 'lucide-react';
import { MouseEventHandler, useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { UseEditMcpReturnType } from './use-edit-mcp';
import { useExportMcp } from './use-export-mcp';
```

**Functions/Constants** (2): McpOperation, handleDelete


## Detailed Component Walkthrough

### `McpOperation`
**Type**: Function/Component
**Parameters**: `{
  mcpId,
  showEditModal,
}: { mcpId: string } & Pick<UseEditMcpReturnType, 'showEditModal'>`


## Dependencies and Relationships

**External Dependencies** (6): @/components/confirm-delete-dialog, @/components/ui/tooltip, @/hooks/use-mcp-request, lucide-react, react, react-i18next
**Relative Imports** (2): ./use-edit-mcp, ./use-export-mcp

**Related Files in `web/src/pages/profile-setting/mcp/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_mcp-operation.tsx`, `mcp-operation_test.tsx`