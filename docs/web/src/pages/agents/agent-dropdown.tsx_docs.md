# File Documentation: agent-dropdown.tsx

## File Metadata
- **Path**: `web/src/pages/agents/agent-dropdown.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,959 bytes (1.91 KB)
- **Lines**: 65
- **Words**: 138
- **Characters**: 1,959
- **Last Modified**: 2025-11-19T02:13:24.679587
- **Extension**: `.tsx`

## Original Source

```tsx
import { ConfirmDeleteDialog } from '@/components/confirm-delete-dialog';
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu';
import { useDeleteAgent } from '@/hooks/use-agent-request';
import { IFlow } from '@/interfaces/database/agent';
import { PenLine, Trash2 } from 'lucide-react';
import { MouseEventHandler, PropsWithChildren, useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { useRenameAgent } from './use-rename-agent';

export function AgentDropdown({
  children,
  showAgentRenameModal,
  agent: agent,
}: PropsWithChildren &
  Pick<ReturnType<typeof useRenameAgent>, 'showAgentRenameModal'> & {
    agent: IFlow;
  }) {
  const { t } = useTranslation();
  const { deleteAgent } = useDeleteAgent();

  const handleShowAgentRenameModal: MouseEventHandler<HTMLDivElement> =
    useCallback(
      (e) => {
        e.stopPropagation();
        showAgentRenameModal(agent);
      },
      [agent, showAgentRenameModal],
    );

  const handleDelete: MouseEventHandler<HTMLDivElement> = useCallback(() => {
    deleteAgent([agent.id]);
  }, [agent.id, deleteAgent]);

  return (
    <DropdownMenu>
      <DropdownMenuTrigger asChild>{children}</DropdownMenuTrigger>
      <DropdownMenuContent>
        <DropdownMenuItem onClick={handleShowAgentRenameModal}>
          {t('common.rename')} <PenLine />
        </DropdownMenuItem>
        <DropdownMenuSeparator />
        <ConfirmDeleteDialog onOk={handleDelete}>
          <DropdownMenuItem
            className="text-state-error"
            onSelect={(e) => {
              e.preventDefault();
            }}
            onClick={(e) => {
              e.stopPropagation();
            }}
          >
            {t('common.delete')} <Trash2 />
          </DropdownMenuItem>
        </ConfirmDeleteDialog>
      </DropdownMenuContent>
    </DropdownMenu>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agents/agent-dropdown.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): AgentDropdown
**Imports** (7): @/components/confirm-delete-dialog, @/hooks/use-agent-request, @/interfaces/database/agent, lucide-react, react, react-i18next, ./use-rename-agent

## Detailed Component Breakdown

### Component/Function: `AgentDropdown`


## Dependencies & Imports

- `./use-rename-agent`
- `@/components/confirm-delete-dialog`
- `@/hooks/use-agent-request`
- `@/interfaces/database/agent`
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

- Potential test files: `web/src/pages/agents/agent-dropdown.tsx`, `web/src/pages/agents/agent-dropdown.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [agent-dropdown.tsx_kw.md](./agent-dropdown.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.765245*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
