# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/run-sheet/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,991 bytes (1.94 KB)
- **Lines**: 70
- **Words**: 167
- **Characters**: 1,991
- **Last Modified**: 2025-11-19T02:13:24.674587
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
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { BeginId } from '../constant';
import DebugContent from '../debug-content';
import { useGetBeginNodeDataInputs } from '../hooks/use-get-begin-query';
import { useSaveGraphBeforeOpeningDebugDrawer } from '../hooks/use-save-graph';
import { BeginQuery } from '../interface';
import useGraphStore from '../store';
import { buildBeginQueryWithObject } from '../utils';

const RunSheet = ({
  hideModal,
  showModal: showChatModal,
}: IModalProps<any>) => {
  const { t } = useTranslation();
  const { updateNodeForm, getNode } = useGraphStore((state) => state);

  const inputs = useGetBeginNodeDataInputs();

  const { handleRun, loading } = useSaveGraphBeforeOpeningDebugDrawer(
    showChatModal!,
  );

  const handleRunAgent = useCallback(
    (nextValues: BeginQuery[]) => {
      const beginNode = getNode(BeginId);
      const inputs: Record<string, BeginQuery> = beginNode?.data.form.inputs;

      const nextInputs = buildBeginQueryWithObject(inputs, nextValues);

      const currentNodes = updateNodeForm(BeginId, nextInputs, ['inputs']);
      handleRun(currentNodes);
      hideModal?.();
    },
    [getNode, handleRun, hideModal, updateNodeForm],
  );

  const onOk = useCallback(
    async (nextValues: any[]) => {
      handleRunAgent(nextValues);
    },
    [handleRunAgent],
  );

  return (
    <Sheet onOpenChange={hideModal} open modal={false}>
      <SheetContent className={cn('top-20 p-2')}>
        <SheetHeader>
          <SheetTitle>{t('flow.testRun')}</SheetTitle>
          <DebugContent
            ok={onOk}
            parameters={inputs}
            loading={loading}
          ></DebugContent>
        </SheetHeader>
      </SheetContent>
    </Sheet>
  );
};

export default RunSheet;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/run-sheet/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): RunSheet
**Imports** (11): @/interfaces/common, @/lib/utils, react, react-i18next, ../constant, ../debug-content, ../hooks/use-get-begin-query, ../hooks/use-save-graph, ../interface, ../store, ../utils

## Detailed Component Breakdown

### Component/Function: `RunSheet`


## Dependencies & Imports

- `../constant`
- `../debug-content`
- `../hooks/use-get-begin-query`
- `../hooks/use-save-graph`
- `../interface`
- `../store`
- `../utils`
- `@/interfaces/common`
- `@/lib/utils`
- `react-i18next`
- `react`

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

- Potential test files: `web/src/pages/agent/run-sheet/index.tsx`, `web/src/pages/agent/run-sheet/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.697076*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
