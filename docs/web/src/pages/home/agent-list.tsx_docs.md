# File Documentation: agent-list.tsx

## File Metadata
- **Path**: `web/src/pages/home/agent-list.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,427 bytes (1.39 KB)
- **Lines**: 49
- **Words**: 106
- **Characters**: 1,427
- **Last Modified**: 2025-11-19T02:13:24.771588
- **Extension**: `.tsx`

## Original Source

```tsx
import { HomeCard } from '@/components/home-card';
import { MoreButton } from '@/components/more-button';
import { RenameDialog } from '@/components/rename-dialog';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useFetchAgentListByPage } from '@/hooks/use-agent-request';
import { AgentDropdown } from '../agents/agent-dropdown';
import { useRenameAgent } from '../agents/use-rename-agent';

export function Agents() {
  const { data } = useFetchAgentListByPage();
  const { navigateToAgent } = useNavigatePage();
  const {
    agentRenameLoading,
    initialAgentName,
    onAgentRenameOk,
    agentRenameVisible,
    hideAgentRenameModal,
    showAgentRenameModal,
  } = useRenameAgent();

  return (
    <>
      {data.slice(0, 10).map((x) => (
        <HomeCard
          key={x.id}
          data={{ name: x.title, ...x } as any}
          onClick={navigateToAgent(x.id)}
          moreDropdown={
            <AgentDropdown
              showAgentRenameModal={showAgentRenameModal}
              agent={x}
            >
              <MoreButton></MoreButton>
            </AgentDropdown>
          }
        ></HomeCard>
      ))}
      {agentRenameVisible && (
        <RenameDialog
          hideModal={hideAgentRenameModal}
          onOk={onAgentRenameOk}
          initialName={initialAgentName}
          loading={agentRenameLoading}
        ></RenameDialog>
      )}
    </>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/home/agent-list.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): Agents
**Imports** (7): @/components/home-card, @/components/more-button, @/components/rename-dialog, @/hooks/logic-hooks/navigate-hooks, @/hooks/use-agent-request, ../agents/agent-dropdown, ../agents/use-rename-agent

## Detailed Component Breakdown

### Component/Function: `Agents`


## Dependencies & Imports

- `../agents/agent-dropdown`
- `../agents/use-rename-agent`
- `@/components/home-card`
- `@/components/more-button`
- `@/components/rename-dialog`
- `@/hooks/logic-hooks/navigate-hooks`
- `@/hooks/use-agent-request`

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

- Potential test files: `web/src/pages/home/agent-list.tsx`, `web/src/pages/home/agent-list.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [agent-list.tsx_kw.md](./agent-list.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.691163*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
