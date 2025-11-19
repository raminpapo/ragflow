# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/pipeline-run-sheet/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 889 bytes (0.87 KB)
- **Lines**: 32
- **Words**: 84
- **Characters**: 889
- **Last Modified**: 2025-11-19T02:13:24.673587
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
import { useTranslation } from 'react-i18next';
import { RunDataflowType } from '../hooks/use-run-dataflow';
import { UploaderForm } from './uploader';

type RunSheetProps = IModalProps<any> &
  Pick<RunDataflowType, 'run' | 'loading'>;

const PipelineRunSheet = ({ hideModal, run, loading }: RunSheetProps) => {
  const { t } = useTranslation();

  return (
    <Sheet onOpenChange={hideModal} open modal={false}>
      <SheetContent className={cn('top-20 p-2')}>
        <SheetHeader>
          <SheetTitle>{t('flow.testRun')}</SheetTitle>
          <UploaderForm ok={run} loading={loading}></UploaderForm>
        </SheetHeader>
      </SheetContent>
    </Sheet>
  );
};

export default PipelineRunSheet;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/pipeline-run-sheet/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): PipelineRunSheet
**Imports** (5): @/interfaces/common, @/lib/utils, react-i18next, ../hooks/use-run-dataflow, ./uploader

## Detailed Component Breakdown

### Component/Function: `PipelineRunSheet`


## Dependencies & Imports

- `../hooks/use-run-dataflow`
- `./uploader`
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

- Potential test files: `web/src/pages/agent/pipeline-run-sheet/index.tsx`, `web/src/pages/agent/pipeline-run-sheet/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.689646*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
