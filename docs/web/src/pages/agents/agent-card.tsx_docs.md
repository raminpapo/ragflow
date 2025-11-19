# File Documentation: agent-card.tsx

## File Metadata
- **Path**: `web/src/pages/agents/agent-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,536 bytes (1.50 KB)
- **Lines**: 44
- **Words**: 129
- **Characters**: 1,536
- **Last Modified**: 2025-11-19T02:13:24.679587
- **Extension**: `.tsx`

## Original Source

```tsx
import { HomeCard } from '@/components/home-card';
import { MoreButton } from '@/components/more-button';
import { SharedBadge } from '@/components/shared-badge';
import { Button } from '@/components/ui/button';
import { AgentCategory } from '@/constants/agent';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { IFlow } from '@/interfaces/database/agent';
import { Route } from 'lucide-react';
import { AgentDropdown } from './agent-dropdown';
import { useRenameAgent } from './use-rename-agent';

export type DatasetCardProps = {
  data: IFlow;
} & Pick<ReturnType<typeof useRenameAgent>, 'showAgentRenameModal'>;

export function AgentCard({ data, showAgentRenameModal }: DatasetCardProps) {
  const { navigateToAgent } = useNavigatePage();

  return (
    <HomeCard
      data={{ ...data, name: data.title, description: data.description || '' }}
      moreDropdown={
        <AgentDropdown showAgentRenameModal={showAgentRenameModal} agent={data}>
          <MoreButton></MoreButton>
        </AgentDropdown>
      }
      sharedBadge={<SharedBadge>{data.nickname}</SharedBadge>}
      onClick={
        // data.canvas_category === AgentCategory.DataflowCanvas
        //   ? navigateToDataflow(data.id)
        //   :
        navigateToAgent(data?.id, data.canvas_category as AgentCategory)
      }
      icon={
        data.canvas_category === AgentCategory.DataflowCanvas && (
          <Button variant={'ghost'} size={'sm'}>
            <Route />
          </Button>
        )
      }
    />
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agents/agent-card.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): type, AgentCard
**Imports** (10): @/components/home-card, @/components/more-button, @/components/shared-badge, @/components/ui/button, @/constants/agent, @/hooks/logic-hooks/navigate-hooks, @/interfaces/database/agent, lucide-react, ./agent-dropdown, ./use-rename-agent

## Detailed Component Breakdown

### Component/Function: `AgentCard`


## Dependencies & Imports

- `./agent-dropdown`
- `./use-rename-agent`
- `@/components/home-card`
- `@/components/more-button`
- `@/components/shared-badge`
- `@/components/ui/button`
- `@/constants/agent`
- `@/hooks/logic-hooks/navigate-hooks`
- `@/interfaces/database/agent`
- `lucide-react`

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

- Potential test files: `web/src/pages/agents/agent-card.tsx`, `web/src/pages/agents/agent-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [agent-card.tsx_kw.md](./agent-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.760646*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
