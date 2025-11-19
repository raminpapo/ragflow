# File Documentation: chat-card.tsx

## File Metadata
- **Path**: `web/src/pages/next-chats/chat-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 958 bytes (0.94 KB)
- **Lines**: 32
- **Words**: 85
- **Characters**: 958
- **Last Modified**: 2025-11-19T02:13:24.778588
- **Extension**: `.tsx`

## Original Source

```tsx
import { HomeCard } from '@/components/home-card';
import { MoreButton } from '@/components/more-button';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { IDialog } from '@/interfaces/database/chat';
import { ChatDropdown } from './chat-dropdown';
import { useRenameChat } from './hooks/use-rename-chat';

export type IProps = {
  data: IDialog;
} & Pick<ReturnType<typeof useRenameChat>, 'showChatRenameModal'>;

export function ChatCard({ data, showChatRenameModal }: IProps) {
  const { navigateToChat } = useNavigatePage();

  return (
    <HomeCard
      data={{
        name: data.name,
        description: data.description,
        avatar: data.icon,
        update_time: data.update_time,
      }}
      moreDropdown={
        <ChatDropdown chat={data} showChatRenameModal={showChatRenameModal}>
          <MoreButton></MoreButton>
        </ChatDropdown>
      }
      onClick={navigateToChat(data?.id)}
    />
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/next-chats/chat-card.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): type, ChatCard
**Imports** (6): @/components/home-card, @/components/more-button, @/hooks/logic-hooks/navigate-hooks, @/interfaces/database/chat, ./chat-dropdown, ./hooks/use-rename-chat

## Detailed Component Breakdown

### Component/Function: `ChatCard`


## Dependencies & Imports

- `./chat-dropdown`
- `./hooks/use-rename-chat`
- `@/components/home-card`
- `@/components/more-button`
- `@/hooks/logic-hooks/navigate-hooks`
- `@/interfaces/database/chat`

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

- Potential test files: `web/src/pages/next-chats/chat-card.tsx`, `web/src/pages/next-chats/chat-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [chat-card.tsx_kw.md](./chat-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.750687*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
