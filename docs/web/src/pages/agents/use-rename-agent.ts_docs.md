# File Documentation: use-rename-agent.ts

## File Metadata
- **Path**: `web/src/pages/agents/use-rename-agent.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,300 bytes (1.27 KB)
- **Lines**: 47
- **Words**: 96
- **Characters**: 1,300
- **Last Modified**: 2025-11-19T02:13:24.684587
- **Extension**: `.ts`

## Original Source

```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useUpdateAgentSetting } from '@/hooks/use-agent-request';
import { IFlow } from '@/interfaces/database/agent';
import { pick } from 'lodash';
import { useCallback, useState } from 'react';

export const useRenameAgent = () => {
  const [agent, setAgent] = useState<IFlow>({} as IFlow);
  const {
    visible: agentRenameVisible,
    hideModal: hideAgentRenameModal,
    showModal: showAgentRenameModal,
  } = useSetModalState();
  const { updateAgentSetting, loading } = useUpdateAgentSetting();

  const onAgentRenameOk = useCallback(
    async (name: string) => {
      const ret = await updateAgentSetting({
        ...pick(agent, ['id', 'avatar', 'description', 'permission']),
        title: name,
      });

      if (ret === 0) {
        hideAgentRenameModal();
      }
    },
    [updateAgentSetting, agent, hideAgentRenameModal],
  );

  const handleShowAgentRenameModal = useCallback(
    async (record: IFlow) => {
      setAgent(record);
      showAgentRenameModal();
    },
    [showAgentRenameModal],
  );

  return {
    agentRenameLoading: loading,
    initialAgentName: agent?.title,
    onAgentRenameOk,
    agentRenameVisible,
    hideAgentRenameModal,
    showAgentRenameModal: handleShowAgentRenameModal,
  };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agents/use-rename-agent.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useRenameAgent
**Imports** (5): @/hooks/common-hooks, @/hooks/use-agent-request, @/interfaces/database/agent, lodash, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/common-hooks`
- `@/hooks/use-agent-request`
- `@/interfaces/database/agent`
- `lodash`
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

- Potential test files: `web/src/pages/agents/use-rename-agent.ts`, `web/src/pages/agents/use-rename-agent.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [use-rename-agent.ts_kw.md](./use-rename-agent.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.832023*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
