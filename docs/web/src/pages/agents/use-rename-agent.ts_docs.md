# Documentation: use-rename-agent.ts

**Path**: `web/src/pages/agents/use-rename-agent.ts`  
**Lines**: 47  
**Size**: 1300 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (5 total):
```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useUpdateAgentSetting } from '@/hooks/use-agent-request';
import { IFlow } from '@/interfaces/database/agent';
import { pick } from 'lodash';
import { useCallback, useState } from 'react';
```

**Functions/Constants** (4): useRenameAgent, onAgentRenameOk, ret, handleShowAgentRenameModal


## Detailed Component Walkthrough

### `useRenameAgent`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (5): @/hooks/common-hooks, @/hooks/use-agent-request, @/interfaces/database/agent, lodash, react

**Related Files in `web/src/pages/agents/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-rename-agent.ts`, `use-rename-agent_test.ts`