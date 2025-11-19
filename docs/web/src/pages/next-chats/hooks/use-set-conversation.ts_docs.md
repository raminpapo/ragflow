# File Documentation: use-set-conversation.ts

## File Metadata
- **Path**: `web/src/pages/next-chats/hooks/use-set-conversation.ts`
- **Type**: TypeScript Source Code
- **Size**: 872 bytes (0.85 KB)
- **Lines**: 36
- **Words**: 65
- **Characters**: 872
- **Last Modified**: 2025-11-19T02:13:24.787588
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/next-chats/hooks/use-set-conversation.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useSetConversation
**Imports** (4): @/constants/chat, @/hooks/use-chat-request, react, umi

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/constants/chat`
- `@/hooks/use-chat-request`
- `react`
- `umi`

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

- Potential test files: `web/src/pages/next-chats/hooks/use-set-conversation.ts`, `web/src/pages/next-chats/hooks/use-set-conversation.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [use-set-conversation.ts_kw.md](./use-set-conversation.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.851623*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
