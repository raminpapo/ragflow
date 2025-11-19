# Documentation: use-values.ts

**Path**: `web/src/pages/agent/form/tool-form/mcp-form/use-values.ts`  
**Lines**: 27  
**Size**: 730 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (4 total):
```typescript
import useGraphStore from '@/pages/agent/store';
import { getAgentNodeMCP } from '@/pages/agent/utils';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
```

**Functions/Constants** (5): useValues, values, agentNode, mcpList, formData


## Detailed Component Walkthrough

### `useValues`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/pages/agent/store, @/pages/agent/utils, lodash, react

**Related Files in `web/src/pages/agent/form/tool-form/mcp-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-values.ts`, `use-values_test.ts`