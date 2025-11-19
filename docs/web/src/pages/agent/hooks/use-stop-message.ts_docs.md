# Documentation: use-stop-message.ts

**Path**: `web/src/pages/agent/hooks/use-stop-message.ts`  
**Lines**: 37  
**Size**: 914 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (2 total):
```typescript
import { useCancelConversation } from '@/hooks/use-agent-request';
import { useCallback, useEffect } from 'react';
```

**Functions/Constants** (4): useStopMessage, stopMessage, useStopMessageUnmount, handleBeforeUnload


## Detailed Component Walkthrough

### `useStopMessage`
**Type**: Function/Component

### `useStopMessageUnmount`
**Type**: Function/Component
**Parameters**: `chatVisible: boolean, taskId?: string`


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/use-agent-request, react

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-stop-message.ts`, `use-stop-message_test.ts`