# Documentation: chat-sheet.tsx

**Path**: `web/src/pages/agent/chat/chat-sheet.tsx`  
**Lines**: 27  
**Size**: 891 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Sheet, SheetContent, SheetTitle } from '@/components/ui/sheet';
import { IModalProps } from '@/interfaces/common';
import { cn } from '@/lib/utils';
import { useTranslation } from 'react-i18next';
import { useIsTaskMode } from '../hooks/use-get-begin-query';
import AgentChatBox from './box';

export function ChatSheet({ hideModal }: IModalProps<any>) {
  const { t } = useTranslation();
  const isTaskMode = useIsTaskMode();

  return (
    <Sheet open modal={false} onOpenChange={hideModal}>
      <SheetContent
        className={cn('top-20 bottom-0 p-0 flex flex-col h-auto')}
        onInteractOutside={(e) => e.preventDefault()}
      >
        <SheetTitle className="hidden"></SheetTitle>
        <div className="pl-5 pt-2">
          {t(isTaskMode ? 'flow.task' : 'chat.chat')}
        </div>
        <AgentChatBox></AgentChatBox>
      </SheetContent>
    </Sheet>
  );
}

```

## Overview

**Imports** (6 total):
```typescript
import { Sheet, SheetContent, SheetTitle } from '@/components/ui/sheet';
import { IModalProps } from '@/interfaces/common';
import { cn } from '@/lib/utils';
import { useTranslation } from 'react-i18next';
import { useIsTaskMode } from '../hooks/use-get-begin-query';
import AgentChatBox from './box';
```

**Functions/Constants** (2): ChatSheet, isTaskMode


## Detailed Component Walkthrough

### `ChatSheet`
**Type**: Function/Component
**Parameters**: `{ hideModal }: IModalProps<any>`


## Dependencies and Relationships

**External Dependencies** (4): @/components/ui/sheet, @/interfaces/common, @/lib/utils, react-i18next
**Relative Imports** (2): ../hooks/use-get-begin-query, ./box

**Related Files in `web/src/pages/agent/chat/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_chat-sheet.tsx`, `chat-sheet_test.tsx`