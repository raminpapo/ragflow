# Documentation: use-click-card.ts

**Path**: `web/src/pages/next-chats/hooks/use-click-card.ts`  
**Lines**: 25  
**Size**: 791 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useClickConversationCard } from '@/hooks/use-chat-request';
import { useCallback, useState } from 'react';

export function useHandleClickConversationCard() {
  const [controller, setController] = useState(new AbortController());
  const { handleClickConversation } = useClickConversationCard();

  const stopOutputMessage = useCallback(() => {
    setController((pre) => {
      pre.abort();
      return new AbortController();
    });
  }, []);

  const handleConversationCardClick = useCallback(
    (conversationId: string, isNew: boolean) => {
      handleClickConversation(conversationId, isNew ? 'true' : '');
      stopOutputMessage();
    },
    [handleClickConversation, stopOutputMessage],
  );

  return { controller, handleConversationCardClick, stopOutputMessage };
}

```

## Overview

**Imports** (2 total):
```typescript
import { useClickConversationCard } from '@/hooks/use-chat-request';
import { useCallback, useState } from 'react';
```

**Functions/Constants** (3): useHandleClickConversationCard, stopOutputMessage, handleConversationCardClick


## Detailed Component Walkthrough

### `useHandleClickConversationCard`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/use-chat-request, react

**Related Files in `web/src/pages/next-chats/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-click-card.ts`, `use-click-card_test.ts`