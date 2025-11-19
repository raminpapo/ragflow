# Documentation: chat-card.tsx

**Path**: `web/src/pages/next-chats/chat-card.tsx`  
**Lines**: 32  
**Size**: 958 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (6 total):
```typescript
import { HomeCard } from '@/components/home-card';
import { MoreButton } from '@/components/more-button';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { IDialog } from '@/interfaces/database/chat';
import { ChatDropdown } from './chat-dropdown';
import { useRenameChat } from './hooks/use-rename-chat';
```

**Type Definitions** (1): IProps

**Functions/Constants** (1): ChatCard


## Detailed Component Walkthrough

### `ChatCard`
**Type**: Function/Component
**Parameters**: `{ data, showChatRenameModal }: IProps`


## Dependencies and Relationships

**External Dependencies** (4): @/components/home-card, @/components/more-button, @/hooks/logic-hooks/navigate-hooks, @/interfaces/database/chat
**Relative Imports** (2): ./chat-dropdown, ./hooks/use-rename-chat

**Related Files in `web/src/pages/next-chats/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_chat-card.tsx`, `chat-card_test.tsx`