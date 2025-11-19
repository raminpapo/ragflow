# File Documentation: use-watch-change.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/tool-form/use-watch-change.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,205 bytes (1.18 KB)
- **Lines**: 40
- **Words**: 99
- **Characters**: 1,205
- **Last Modified**: 2025-11-19T02:13:24.647587
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/tool-form/use-watch-change.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useWatchFormChange
**Imports** (4): react, react-hook-form, ../../store, ../../utils

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../store`
- `../../utils`
- `react-hook-form`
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

- Potential test files: `web/src/pages/agent/form/tool-form/use-watch-change.ts`, `web/src/pages/agent/form/tool-form/use-watch-change.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [use-watch-change.ts_kw.md](./use-watch-change.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.396638*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
