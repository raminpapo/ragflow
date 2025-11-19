# File Documentation: use-fetch-pipeline-log.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-fetch-pipeline-log.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,301 bytes (1.27 KB)
- **Lines**: 57
- **Words**: 99
- **Characters**: 1,301
- **Last Modified**: 2025-11-19T02:13:24.663587
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-fetch-pipeline-log.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): useFetchPipelineLog, type
**Imports** (3): @/hooks/use-agent-request, lodash, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/use-agent-request`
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

- Potential test files: `web/src/pages/agent/hooks/use-fetch-pipeline-log.ts`, `web/src/pages/agent/hooks/use-fetch-pipeline-log.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [use-fetch-pipeline-log.ts_kw.md](./use-fetch-pipeline-log.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.564206*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
