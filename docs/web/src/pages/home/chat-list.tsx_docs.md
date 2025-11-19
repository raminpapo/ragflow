# File Documentation: chat-list.tsx

## File Metadata
- **Path**: `web/src/pages/home/chat-list.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,546 bytes (1.51 KB)
- **Lines**: 53
- **Words**: 121
- **Characters**: 1,546
- **Last Modified**: 2025-11-19T02:13:24.772588
- **Extension**: `.tsx`

## Original Source

```tsx
import { HomeCard } from '@/components/home-card';
import { MoreButton } from '@/components/more-button';
import { RenameDialog } from '@/components/rename-dialog';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useFetchDialogList } from '@/hooks/use-chat-request';
import { useTranslation } from 'react-i18next';
import { ChatDropdown } from '../next-chats/chat-dropdown';
import { useRenameChat } from '../next-chats/hooks/use-rename-chat';

export function ChatList() {
  const { t } = useTranslation();
  const { data } = useFetchDialogList();
  const { navigateToChat } = useNavigatePage();

  const {
    initialChatName,
    chatRenameVisible,
    showChatRenameModal,
    hideChatRenameModal,
    onChatRenameOk,
    chatRenameLoading,
  } = useRenameChat();

  return (
    <>
      {data.dialogs.slice(0, 10).map((x) => (
        <HomeCard
          key={x.id}
          data={{
            avatar: x.icon,
            ...x,
          }}
          onClick={navigateToChat(x.id)}
          moreDropdown={
            <ChatDropdown chat={x} showChatRenameModal={showChatRenameModal}>
              <MoreButton></MoreButton>
            </ChatDropdown>
          }
        ></HomeCard>
      ))}
      {chatRenameVisible && (
        <RenameDialog
          hideModal={hideChatRenameModal}
          onOk={onChatRenameOk}
          initialName={initialChatName}
          loading={chatRenameLoading}
          title={initialChatName || t('chat.createChat')}
        ></RenameDialog>
      )}
    </>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/home/chat-list.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ChatList
**Imports** (8): @/components/home-card, @/components/more-button, @/components/rename-dialog, @/hooks/logic-hooks/navigate-hooks, @/hooks/use-chat-request, react-i18next, ../next-chats/chat-dropdown, ../next-chats/hooks/use-rename-chat

## Detailed Component Breakdown

### Component/Function: `ChatList`


## Dependencies & Imports

- `../next-chats/chat-dropdown`
- `../next-chats/hooks/use-rename-chat`
- `@/components/home-card`
- `@/components/more-button`
- `@/components/rename-dialog`
- `@/hooks/logic-hooks/navigate-hooks`
- `@/hooks/use-chat-request`
- `react-i18next`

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

- Potential test files: `web/src/pages/home/chat-list.tsx`, `web/src/pages/home/chat-list.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [chat-list.tsx_kw.md](./chat-list.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.705595*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
