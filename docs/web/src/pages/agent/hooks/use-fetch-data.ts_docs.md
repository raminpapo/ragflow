# Documentation: use-fetch-data.ts

**Path**: `web/src/pages/agent/hooks/use-fetch-data.ts`  
**Lines**: 20  
**Size**: 538 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useFetchAgent } from '@/hooks/use-agent-request';
import { IGraph } from '@/interfaces/database/flow';
import { useEffect } from 'react';
import { useSetGraphInfo } from './use-set-graph';

export const useFetchDataOnMount = () => {
  const { loading, data, refetch } = useFetchAgent();
  const setGraphInfo = useSetGraphInfo();

  useEffect(() => {
    setGraphInfo(data?.dsl?.graph ?? ({} as IGraph));
  }, [setGraphInfo, data]);

  useEffect(() => {
    refetch();
  }, [refetch]);

  return { loading, flowDetail: data };
};

```

## Overview

**Imports** (4 total):
```typescript
import { useFetchAgent } from '@/hooks/use-agent-request';
import { IGraph } from '@/interfaces/database/flow';
import { useEffect } from 'react';
import { useSetGraphInfo } from './use-set-graph';
```

**Functions/Constants** (2): useFetchDataOnMount, setGraphInfo


## Detailed Component Walkthrough

### `useFetchDataOnMount`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/use-agent-request, @/interfaces/database/flow, react
**Relative Imports** (1): ./use-set-graph

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-fetch-data.ts`, `use-fetch-data_test.ts`