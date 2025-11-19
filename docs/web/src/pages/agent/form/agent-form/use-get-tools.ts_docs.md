# Documentation: use-get-tools.ts

**Path**: `web/src/pages/agent/form/agent-form/use-get-tools.ts`  
**Lines**: 27  
**Size**: 728 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { IAgentForm } from '@/interfaces/database/agent';
import { get } from 'lodash';
import { useContext, useMemo } from 'react';
import { AgentFormContext } from '../../context';

export function useGetAgentToolNames() {
  const node = useContext(AgentFormContext);

  const toolNames = useMemo(() => {
    const tools: IAgentForm['tools'] = get(node, 'data.form.tools', []);
    return tools.map((x) => x.component_name);
  }, [node]);

  return { toolNames };
}

export function useGetAgentMCPIds() {
  const node = useContext(AgentFormContext);

  const mcpIds = useMemo(() => {
    const ids: IAgentForm['mcp'] = get(node, 'data.form.mcp', []);
    return ids.map((x) => x.mcp_id);
  }, [node]);

  return { mcpIds };
}

```

## Overview

**Imports** (4 total):
```typescript
import { IAgentForm } from '@/interfaces/database/agent';
import { get } from 'lodash';
import { useContext, useMemo } from 'react';
import { AgentFormContext } from '../../context';
```

**Functions/Constants** (8): useGetAgentToolNames, node, toolNames, tools, useGetAgentMCPIds, node, mcpIds, ids


## Detailed Component Walkthrough

### `useGetAgentToolNames`
**Type**: Function/Component

### `useGetAgentMCPIds`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/interfaces/database/agent, lodash, react
**Relative Imports** (1): ../../context

**Related Files in `web/src/pages/agent/form/agent-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-get-tools.ts`, `use-get-tools_test.ts`