# Documentation: use-fetch-pipeline-log.ts

**Path**: `web/src/pages/agent/hooks/use-fetch-pipeline-log.ts`  
**Lines**: 57  
**Size**: 1301 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useFetchMessageTrace } from '@/hooks/use-agent-request';
import { isEmpty } from 'lodash';
import { useCallback, useEffect, useMemo } from 'react';

export function useFetchPipelineLog(logSheetVisible: boolean) {
  const {
    setMessageId,
    data,
    loading,
    messageId,
    setISStopFetchTrace,
    isStopFetchTrace,
  } = useFetchMessageTrace();

  const isCompleted = useMemo(() => {
    if (Array.isArray(data)) {
      const latest = data?.at(-1);
      return (
        latest?.component_id === 'END' && !isEmpty(latest?.trace[0].message)
      );
    }
    return false;
  }, [data]);

  const isLogEmpty = !data || !data.length;

  const stopFetchTrace = useCallback(() => {
    setISStopFetchTrace(true);
  }, [setISStopFetchTrace]);

  // cancel request
  useEffect(() => {
    if (isCompleted) {
      stopFetchTrace();
    }
  }, [isCompleted, stopFetchTrace]);

  useEffect(() => {
    if (logSheetVisible) {
      setISStopFetchTrace(false);
    }
  }, [logSheetVisible, setISStopFetchTrace]);

  return {
    logs: data,
    isLogEmpty,
    isCompleted,
    loading,
    isParsing: !isLogEmpty && !isCompleted && !isStopFetchTrace,
    messageId,
    setMessageId,
    stopFetchTrace,
  };
}

export type UseFetchLogReturnType = ReturnType<typeof useFetchPipelineLog>;

```

## Overview

**Imports** (3 total):
```typescript
import { useFetchMessageTrace } from '@/hooks/use-agent-request';
import { isEmpty } from 'lodash';
import { useCallback, useEffect, useMemo } from 'react';
```

**Type Definitions** (1): UseFetchLogReturnType

**Functions/Constants** (5): useFetchPipelineLog, isCompleted, latest, isLogEmpty, stopFetchTrace


## Detailed Component Walkthrough

### `useFetchPipelineLog`
**Type**: Function/Component
**Parameters**: `logSheetVisible: boolean`


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/use-agent-request, lodash, react

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-fetch-pipeline-log.ts`, `use-fetch-pipeline-log_test.ts`