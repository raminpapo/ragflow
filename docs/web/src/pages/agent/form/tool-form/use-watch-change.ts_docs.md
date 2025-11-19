# Documentation: use-watch-change.ts

**Path**: `web/src/pages/agent/form/tool-form/use-watch-change.ts`  
**Lines**: 40  
**Size**: 1205 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../../store';
import { getAgentNodeTools } from '../../utils';

export function useWatchFormChange(form?: UseFormReturn<any>) {
  let values = useWatch({ control: form?.control });
  const { clickedToolId, clickedNodeId, findUpstreamNodeById, updateNodeForm } =
    useGraphStore((state) => state);

  useEffect(() => {
    const agentNode = findUpstreamNodeById(clickedNodeId);
    // Manually triggered form updates are synchronized to the canvas
    if (agentNode && form?.formState.isDirty) {
      const agentNodeId = agentNode?.id;
      const tools = getAgentNodeTools(agentNode);

      values = form?.getValues();
      const nextTools = tools.map((x) => {
        if (x.component_name === clickedToolId) {
          return {
            ...x,
            params: {
              ...values,
            },
          };
        }
        return x;
      });

      const nextValues = {
        ...(agentNode?.data?.form ?? {}),
        tools: nextTools,
      };

      updateNodeForm(agentNodeId, nextValues);
    }
  }, [form?.formState.isDirty, updateNodeForm, values]);
}

```

## Overview

**Imports** (4 total):
```typescript
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../../store';
import { getAgentNodeTools } from '../../utils';
```

**Functions/Constants** (6): useWatchFormChange, agentNode, agentNodeId, tools, nextTools, nextValues


## Detailed Component Walkthrough

### `useWatchFormChange`
**Type**: Function/Component
**Parameters**: `form?: UseFormReturn<any>`


## Dependencies and Relationships

**External Dependencies** (2): react, react-hook-form
**Relative Imports** (2): ../../store, ../../utils

**Related Files in `web/src/pages/agent/form/tool-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-watch-change.ts`, `use-watch-change_test.ts`