# File Documentation: use-stop-message.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-stop-message.ts`
- **Type**: TypeScript Source Code
- **Size**: 914 bytes (0.89 KB)
- **Lines**: 37
- **Words**: 63
- **Characters**: 914
- **Last Modified**: 2025-11-19T02:13:24.668587
- **Extension**: `.ts`

## Original Source

```typescript
import { useCancelConversation } from '@/hooks/use-agent-request';
import { useCallback, useEffect } from 'react';

export function useStopMessage() {
  const { cancelConversation } = useCancelConversation();

  const stopMessage = useCallback(
    (taskId?: string) => {
      if (taskId) {
        cancelConversation(taskId);
      }
    },
    [cancelConversation],
  );

  return { stopMessage };
}

export function useStopMessageUnmount(chatVisible: boolean, taskId?: string) {
  const { stopMessage } = useStopMessage();

  const handleBeforeUnload = useCallback(() => {
    if (chatVisible) {
      stopMessage(taskId);
    }
  }, [chatVisible, stopMessage, taskId]);

  useEffect(() => {
    window.addEventListener('beforeunload', handleBeforeUnload);
    return () => {
      window.removeEventListener('beforeunload', handleBeforeUnload);
    };
  }, [handleBeforeUnload]);

  return { stopMessage };
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-stop-message.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): useStopMessage, useStopMessageUnmount
**Imports** (2): @/hooks/use-agent-request, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/use-agent-request`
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

- Potential test files: `web/src/pages/agent/hooks/use-stop-message.ts`, `web/src/pages/agent/hooks/use-stop-message.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [use-stop-message.ts_kw.md](./use-stop-message.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.627185*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
