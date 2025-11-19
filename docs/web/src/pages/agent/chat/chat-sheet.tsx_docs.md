# File Documentation: chat-sheet.tsx

## File Metadata
- **Path**: `web/src/pages/agent/chat/chat-sheet.tsx`
- **Type**: TypeScript React Component
- **Size**: 891 bytes (0.87 KB)
- **Lines**: 27
- **Words**: 93
- **Characters**: 891
- **Last Modified**: 2025-11-19T02:13:24.579586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/chat/chat-sheet.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ChatSheet
**Imports** (6): @/components/ui/sheet, @/interfaces/common, @/lib/utils, react-i18next, ../hooks/use-get-begin-query, ./box

## Detailed Component Breakdown

### Component/Function: `ChatSheet`


## Dependencies & Imports

- `../hooks/use-get-begin-query`
- `./box`
- `@/components/ui/sheet`
- `@/interfaces/common`
- `@/lib/utils`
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

- Potential test files: `web/src/pages/agent/chat/chat-sheet.tsx`, `web/src/pages/agent/chat/chat-sheet.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [chat-sheet.tsx_kw.md](./chat-sheet.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.801405*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
