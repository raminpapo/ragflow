# Documentation: use-values.ts

**Path**: `web/src/pages/agent/form/tool-form/use-values.ts`  
**Lines**: 52  
**Size**: 1201 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
import { Operator } from '../../constant';
import { useAgentToolInitialValues } from '../../hooks/use-agent-tool-initial-values';
import useGraphStore from '../../store';
import { getAgentNodeTools } from '../../utils';

export enum SearchDepth {
  Basic = 'basic',
  Advanced = 'advanced',
}

export enum Topic {
  News = 'news',
  General = 'general',
}

export function useValues() {
  const { clickedToolId, clickedNodeId, findUpstreamNodeById } = useGraphStore(
    (state) => state,
  );
  const { initializeAgentToolValues } = useAgentToolInitialValues();

  const values = useMemo(() => {
    const agentNode = findUpstreamNodeById(clickedNodeId);
    const tools = getAgentNodeTools(agentNode);

    const formData = tools.find(
      (x) => x.component_name === clickedToolId,
    )?.params;

    if (isEmpty(formData)) {
      const defaultValues = initializeAgentToolValues(
        clickedNodeId as Operator,
      );

      return defaultValues;
    }

    return {
      ...formData,
    };
  }, [
    clickedNodeId,
    clickedToolId,
    findUpstreamNodeById,
    initializeAgentToolValues,
  ]);

  return values;
}

```

## Overview

**Imports** (6 total):
```typescript
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
import { Operator } from '../../constant';
import { useAgentToolInitialValues } from '../../hooks/use-agent-tool-initial-values';
import useGraphStore from '../../store';
import { getAgentNodeTools } from '../../utils';
```

**Functions/Constants** (6): useValues, values, agentNode, tools, formData, defaultValues


## Detailed Component Walkthrough

### `useValues`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): lodash, react
**Relative Imports** (4): ../../constant, ../../hooks/use-agent-tool-initial-values, ../../store, ../../utils

**Related Files in `web/src/pages/agent/form/tool-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-values.ts`, `use-values_test.ts`