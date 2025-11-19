# File Documentation: use-update-tools.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/agent-form/tool-popover/use-update-tools.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,058 bytes (2.01 KB)
- **Lines**: 67
- **Words**: 177
- **Characters**: 2,058
- **Last Modified**: 2025-11-19T02:13:24.588586
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/agent-form/tool-popover/use-update-tools.ts`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (3): useGetNodeTools, useUpdateAgentNodeTools, useDeleteAgentNodeTools
**Imports** (7): @/interfaces/database/agent, @/pages/agent/constant, @/pages/agent/context, @/pages/agent/hooks/use-agent-tool-initial-values, @/pages/agent/store, lodash, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/interfaces/database/agent`
- `@/pages/agent/constant`
- `@/pages/agent/context`
- `@/pages/agent/hooks/use-agent-tool-initial-values`
- `@/pages/agent/store`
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

- Potential test files: `web/src/pages/agent/form/agent-form/tool-popover/use-update-tools.ts`, `web/src/pages/agent/form/agent-form/tool-popover/use-update-tools.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [use-update-tools.ts_kw.md](./use-update-tools.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.901383*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
