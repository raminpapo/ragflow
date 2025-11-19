# File Documentation: use-values.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/tool-form/mcp-form/use-values.ts`
- **Type**: TypeScript Source Code
- **Size**: 730 bytes (0.71 KB)
- **Lines**: 27
- **Words**: 65
- **Characters**: 730
- **Last Modified**: 2025-11-19T02:13:24.644587
- **Extension**: `.ts`

## Original Source

```typescript
import useGraphStore from '@/pages/agent/store';
import { getAgentNodeMCP } from '@/pages/agent/utils';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';

export function useValues() {
  const { clickedToolId, clickedNodeId, findUpstreamNodeById } = useGraphStore(
    (state) => state,
  );

  const values = useMemo(() => {
    const agentNode = findUpstreamNodeById(clickedNodeId);
    const mcpList = getAgentNodeMCP(agentNode);

    const formData =
      mcpList.find((x) => x.mcp_id === clickedToolId)?.tools || {};

    if (isEmpty(formData)) {
      return { items: [] };
    }

    return { items: Object.keys(formData) };
  }, [clickedNodeId, clickedToolId, findUpstreamNodeById]);

  return values;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/tool-form/mcp-form/use-values.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useValues
**Imports** (4): @/pages/agent/store, @/pages/agent/utils, lodash, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/pages/agent/store`
- `@/pages/agent/utils`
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

- Potential test files: `web/src/pages/agent/form/tool-form/mcp-form/use-values.ts`, `web/src/pages/agent/form/tool-form/mcp-form/use-values.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [use-values.ts_kw.md](./use-values.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.370519*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
