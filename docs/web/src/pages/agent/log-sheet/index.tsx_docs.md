# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/log-sheet/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,468 bytes (1.43 KB)
- **Lines**: 51
- **Words**: 117
- **Characters**: 1,468
- **Last Modified**: 2025-11-19T02:13:24.670587
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  Sheet,
  SheetContent,
  SheetHeader,
  SheetTitle,
} from '@/components/ui/sheet';
import { IModalProps } from '@/interfaces/common';
import { cn } from '@/lib/utils';
import { NotebookText } from 'lucide-react';
import 'react18-json-view/src/style.css';
import { useCacheChatLog } from '../hooks/use-cache-chat-log';
import { WorkFlowTimeline } from './workflow-timeline';

type LogSheetProps = IModalProps<any> &
  Pick<
    ReturnType<typeof useCacheChatLog>,
    'currentEventListWithoutMessageById' | 'currentMessageId'
  > & { sendLoading: boolean };

export function LogSheet({
  hideModal,
  currentEventListWithoutMessageById,
  currentMessageId,
  sendLoading,
}: LogSheetProps) {
  return (
    <Sheet open onOpenChange={hideModal} modal={false}>
      <SheetContent
        className={cn('top-20 right-[620px]')}
        onInteractOutside={(e) => e.preventDefault()}
      >
        <SheetHeader>
          <SheetTitle className="flex items-center gap-1">
            <NotebookText className="size-4" />
            Log
          </SheetTitle>
        </SheetHeader>
        <section className="max-h-[82vh] overflow-auto mt-6">
          <WorkFlowTimeline
            currentEventListWithoutMessage={currentEventListWithoutMessageById(
              currentMessageId,
            )}
            currentMessageId={currentMessageId}
            sendLoading={sendLoading}
          />
        </section>
      </SheetContent>
    </Sheet>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/log-sheet/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): LogSheet
**Imports** (5): @/interfaces/common, @/lib/utils, lucide-react, ../hooks/use-cache-chat-log, ./workflow-timeline

## Detailed Component Breakdown

### Component/Function: `LogSheet`


## Dependencies & Imports

- `../hooks/use-cache-chat-log`
- `./workflow-timeline`
- `@/interfaces/common`
- `@/lib/utils`
- `lucide-react`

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

- Potential test files: `web/src/pages/agent/log-sheet/index.tsx`, `web/src/pages/agent/log-sheet/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.651287*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
