# Documentation: conversation-dropdown.tsx

**Path**: `web/src/pages/next-chats/chat/conversation-dropdown.tsx`  
**Lines**: 49  
**Size**: 1461 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { ConfirmDeleteDialog } from '@/components/confirm-delete-dialog';
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu';
import { useRemoveConversation } from '@/hooks/use-chat-request';
import { IConversation } from '@/interfaces/database/chat';
import { Trash2 } from 'lucide-react';
import { MouseEventHandler, PropsWithChildren, useCallback } from 'react';
import { useTranslation } from 'react-i18next';

export function ConversationDropdown({
  children,
  conversation,
}: PropsWithChildren & {
  conversation: IConversation;
}) {
  const { t } = useTranslation();

  const { removeConversation } = useRemoveConversation();

  const handleDelete: MouseEventHandler<HTMLDivElement> = useCallback(() => {
    removeConversation([conversation.id]);
  }, [conversation.id, removeConversation]);

  return (
    <DropdownMenu>
      <DropdownMenuTrigger asChild>{children}</DropdownMenuTrigger>
      <DropdownMenuContent>
        <ConfirmDeleteDialog onOk={handleDelete}>
          <DropdownMenuItem
            className="text-state-error"
            onSelect={(e) => {
              e.preventDefault();
            }}
            onClick={(e) => {
              e.stopPropagation();
            }}
          >
            {t('common.delete')} <Trash2 />
          </DropdownMenuItem>
        </ConfirmDeleteDialog>
      </DropdownMenuContent>
    </DropdownMenu>
  );
}

```

## Overview

**Imports** (7 total):
```typescript
import { ConfirmDeleteDialog } from '@/components/confirm-delete-dialog';
import {
import { useRemoveConversation } from '@/hooks/use-chat-request';
import { IConversation } from '@/interfaces/database/chat';
import { Trash2 } from 'lucide-react';
import { MouseEventHandler, PropsWithChildren, useCallback } from 'react';
import { useTranslation } from 'react-i18next';
```

**Functions/Constants** (2): ConversationDropdown, handleDelete


## Detailed Component Walkthrough

### `ConversationDropdown`
**Type**: Function/Component
**Parameters**: `{
  children,
  conversation,
}: PropsWithChildren & {
  conversation: IConversation;
}`


## Dependencies and Relationships

**External Dependencies** (6): @/components/confirm-delete-dialog, @/hooks/use-chat-request, @/interfaces/database/chat, lucide-react, react, react-i18next

**Related Files in `web/src/pages/next-chats/chat/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_conversation-dropdown.tsx`, `conversation-dropdown_test.tsx`