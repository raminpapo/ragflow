# Documentation: index.tsx

**Path**: `web/src/pages/agent/pipeline-run-sheet/index.tsx`  
**Lines**: 32  
**Size**: 889 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (6 total):
```typescript
import {
import { IModalProps } from '@/interfaces/common';
import { cn } from '@/lib/utils';
import { useTranslation } from 'react-i18next';
import { RunDataflowType } from '../hooks/use-run-dataflow';
import { UploaderForm } from './uploader';
```

**Type Definitions** (1): RunSheetProps

**Functions/Constants** (1): PipelineRunSheet


## Detailed Component Walkthrough

### `PipelineRunSheet`
**Type**: Function/Component
**Parameters**: `{ hideModal, run, loading }: RunSheetProps`


## Dependencies and Relationships

**External Dependencies** (3): @/interfaces/common, @/lib/utils, react-i18next
**Relative Imports** (2): ../hooks/use-run-dataflow, ./uploader

**Related Files in `web/src/pages/agent/pipeline-run-sheet/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`