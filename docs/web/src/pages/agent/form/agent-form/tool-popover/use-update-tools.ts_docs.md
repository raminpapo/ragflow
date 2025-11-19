# Documentation: use-update-tools.ts

**Path**: `web/src/pages/agent/form/agent-form/tool-popover/use-update-tools.ts`  
**Lines**: 67  
**Size**: 2058 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { IAgentForm } from '@/interfaces/database/agent';
import { Operator } from '@/pages/agent/constant';
import { AgentFormContext } from '@/pages/agent/context';
import { useAgentToolInitialValues } from '@/pages/agent/hooks/use-agent-tool-initial-values';
import useGraphStore from '@/pages/agent/store';
import { get } from 'lodash';
import { useCallback, useContext, useMemo } from 'react';

export function useGetNodeTools() {
  const node = useContext(AgentFormContext);

  return useMemo(() => {
    const tools: IAgentForm['tools'] = get(node, 'data.form.tools');
    return tools;
  }, [node]);
}

export function useUpdateAgentNodeTools() {
  const { updateNodeForm } = useGraphStore((state) => state);
  const node = useContext(AgentFormContext);
  const tools = useGetNodeTools();
  const { initializeAgentToolValues } = useAgentToolInitialValues();

  const updateNodeTools = useCallback(
    (value: string[]) => {
      if (node?.id) {
        const nextValue = value.reduce<IAgentForm['tools']>((pre, cur) => {
          const tool = tools.find((x) => x.component_name === cur);
          pre.push(
            tool
              ? tool
              : {
                  component_name: cur,
                  name: cur,
                  params: initializeAgentToolValues(cur as Operator),
                },
          );
          return pre;
        }, []);

        updateNodeForm(node?.id, nextValue, ['tools']);
      }
    },
    [initializeAgentToolValues, node?.id, tools, updateNodeForm],
  );

  return { updateNodeTools };
}

export function useDeleteAgentNodeTools() {
  const { updateNodeForm } = useGraphStore((state) => state);
  const tools = useGetNodeTools();
  const node = useContext(AgentFormContext);

  const deleteNodeTool = useCallback(
    (value: string) => () => {
      const nextTools = tools.filter((x) => x.component_name !== value);
      if (node?.id) {
        updateNodeForm(node?.id, nextTools, ['tools']);
      }
    },
    [node?.id, tools, updateNodeForm],
  );

  return { deleteNodeTool };
}

```

## Overview

**Imports** (7 total):
```typescript
import { IAgentForm } from '@/interfaces/database/agent';
import { Operator } from '@/pages/agent/constant';
import { AgentFormContext } from '@/pages/agent/context';
import { useAgentToolInitialValues } from '@/pages/agent/hooks/use-agent-tool-initial-values';
import useGraphStore from '@/pages/agent/store';
import { get } from 'lodash';
import { useCallback, useContext, useMemo } from 'react';
```

**Functions/Constants** (14): useGetNodeTools, node, tools, useUpdateAgentNodeTools, node, tools, updateNodeTools, nextValue, tool, useDeleteAgentNodeTools, tools, node, deleteNodeTool, nextTools


## Detailed Component Walkthrough

### `useGetNodeTools`
**Type**: Function/Component

### `useUpdateAgentNodeTools`
**Type**: Function/Component

### `useDeleteAgentNodeTools`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (7): @/interfaces/database/agent, @/pages/agent/constant, @/pages/agent/context, @/pages/agent/hooks/use-agent-tool-initial-values, @/pages/agent/store, lodash, react

**Related Files in `web/src/pages/agent/form/agent-form/tool-popover/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-update-tools.ts`, `use-update-tools_test.ts`