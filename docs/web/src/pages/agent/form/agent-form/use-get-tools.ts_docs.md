# File Documentation: use-get-tools.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/agent-form/use-get-tools.ts`
- **Type**: TypeScript Source Code
- **Size**: 728 bytes (0.71 KB)
- **Lines**: 27
- **Words**: 75
- **Characters**: 728
- **Last Modified**: 2025-11-19T02:13:24.589586
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/agent-form/use-get-tools.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): useGetAgentToolNames, useGetAgentMCPIds
**Imports** (4): @/interfaces/database/agent, lodash, react, ../../context

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../context`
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

- Potential test files: `web/src/pages/agent/form/agent-form/use-get-tools.ts`, `web/src/pages/agent/form/agent-form/use-get-tools.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [use-get-tools.ts_kw.md](./use-get-tools.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.907537*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
