# Documentation: use-set-conversation.ts

**Path**: `web/src/pages/next-chats/hooks/use-set-conversation.ts`  
**Lines**: 36  
**Size**: 872 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { MessageType } from '@/constants/chat';
import { useUpdateConversation } from '@/hooks/use-chat-request';
import { useCallback } from 'react';
import { useParams } from 'umi';

export const useSetConversation = () => {
  const { id: dialogId } = useParams();
  const { updateConversation } = useUpdateConversation();

  const setConversation = useCallback(
    async (
      message: string,
      isNew: boolean = false,
      conversationId?: string,
    ) => {
      const data = await updateConversation({
        dialog_id: dialogId,
        name: message,
        is_new: isNew,
        conversation_id: conversationId,
        message: [
          {
            role: MessageType.Assistant,
            content: message,
          },
        ],
      });

      return data;
    },
    [updateConversation, dialogId],
  );

  return { setConversation };
};

```

## Overview

**Imports** (4 total):
```typescript
import { MessageType } from '@/constants/chat';
import { useUpdateConversation } from '@/hooks/use-chat-request';
import { useCallback } from 'react';
import { useParams } from 'umi';
```

**Functions/Constants** (3): useSetConversation, setConversation, data


## Detailed Component Walkthrough

### `useSetConversation`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/constants/chat, @/hooks/use-chat-request, react, umi

**Related Files in `web/src/pages/next-chats/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-set-conversation.ts`, `use-set-conversation_test.ts`