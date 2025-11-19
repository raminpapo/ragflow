# File Documentation: use-cache-chat-log.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-cache-chat-log.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,469 bytes (2.41 KB)
- **Lines**: 94
- **Words**: 174
- **Characters**: 2,469
- **Last Modified**: 2025-11-19T02:13:24.661587
- **Extension**: `.ts`

## Original Source

```typescript
import {
  IEventList,
  INodeEvent,
  MessageEventType,
} from '@/hooks/use-send-message';
import { useCallback, useEffect, useMemo, useState } from 'react';

export const ExcludeTypes = [
  MessageEventType.Message,
  MessageEventType.MessageEnd,
];

export function useCacheChatLog() {
  const [eventList, setEventList] = useState<IEventList>([]);
  const [messageIdPool, setMessageIdPool] = useState<
    Record<string, IEventList>
  >({});

  const [currentMessageId, setCurrentMessageId] = useState('');
  useEffect(() => {
    setMessageIdPool((prev) => ({ ...prev, [currentMessageId]: eventList }));
  }, [currentMessageId, eventList]);

  const filterEventListByMessageId = useCallback(
    (messageId: string) => {
      return messageIdPool[messageId]?.filter(
        (x) => x.message_id === messageId,
      );
    },
    [messageIdPool],
  );

  const filterEventListByEventType = useCallback(
    (eventType: string) => {
      return messageIdPool[currentMessageId]?.filter(
        (x) => x.event === eventType,
      );
    },
    [messageIdPool, currentMessageId],
  );

  const clearEventList = useCallback(() => {
    setEventList([]);
    setMessageIdPool({});
  }, []);

  const addEventList = useCallback((events: IEventList, message_id: string) => {
    setEventList((x) => {
      const list = [...x, ...events];
      setMessageIdPool((prev) => ({ ...prev, [message_id]: list }));
      return list;
    });
  }, []);

  const currentEventListWithoutMessage = useMemo(() => {
    const list = messageIdPool[currentMessageId]?.filter(
      (x) =>
        x.message_id === currentMessageId &&
        ExcludeTypes.every((y) => y !== x.event),
    );
    return list as INodeEvent[];
  }, [currentMessageId, messageIdPool]);

  const currentEventListWithoutMessageById = useCallback(
    (messageId: string) => {
      const list = messageIdPool[messageId]?.filter(
        (x) =>
          x.message_id === messageId &&
          ExcludeTypes.every((y) => y !== x.event),
      );
      return list as INodeEvent[];
    },
    [messageIdPool],
  );

  const currentTaskId = useMemo(() => {
    return eventList.at(-1)?.task_id;
  }, [eventList]);

  return {
    eventList,
    currentEventListWithoutMessage,
    currentEventListWithoutMessageById,
    setEventList,
    clearEventList,
    addEventList,
    filterEventListByEventType,
    filterEventListByMessageId,
    setCurrentMessageId,
    currentMessageId,
    currentTaskId,
  };
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-cache-chat-log.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): ExcludeTypes, useCacheChatLog
**Imports** (1): react

## Detailed Component Breakdown

### Component/Function: `ExcludeTypes`


## Dependencies & Imports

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

- Potential test files: `web/src/pages/agent/hooks/use-cache-chat-log.ts`, `web/src/pages/agent/hooks/use-cache-chat-log.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [use-cache-chat-log.ts_kw.md](./use-cache-chat-log.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.528511*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
