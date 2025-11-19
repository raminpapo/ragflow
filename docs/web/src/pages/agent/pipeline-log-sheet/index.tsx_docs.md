# Documentation: index.tsx

**Path**: `web/src/pages/agent/pipeline-log-sheet/index.tsx`  
**Lines**: 115  
**Size**: 3929 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { SkeletonCard } from '@/components/skeleton-card';
import { Button } from '@/components/ui/button';
import {
  Sheet,
  SheetContent,
  SheetHeader,
  SheetTitle,
} from '@/components/ui/sheet';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useFetchAgent } from '@/hooks/use-agent-request';
import { IModalProps } from '@/interfaces/common';
import { cn } from '@/lib/utils';
import { PipelineResultSearchParams } from '@/pages/dataflow-result/constant';
import {
  ArrowUpRight,
  CirclePause,
  Logs,
  SquareArrowOutUpRight,
} from 'lucide-react';
import { useTranslation } from 'react-i18next';
import 'react18-json-view/src/style.css';
import { useParams } from 'umi';
import {
  isEndOutputEmpty,
  useDownloadOutput,
} from '../hooks/use-download-output';
import { UseFetchLogReturnType } from '../hooks/use-fetch-pipeline-log';
import { DataflowTimeline } from './dataflow-timeline';

type LogSheetProps = IModalProps<any> & {
  handleCancel(): void;
  uploadedFileData?: Record<string, any>;
} & Pick<
    UseFetchLogReturnType,
    'isCompleted' | 'isLogEmpty' | 'isParsing' | 'logs' | 'messageId'
  >;

export function PipelineLogSheet({
  hideModal,
  isParsing,
  logs,
  handleCancel,
  isCompleted,
  isLogEmpty,
  messageId,
  uploadedFileData,
}: LogSheetProps) {
  const { t } = useTranslation();
  const { id } = useParams();
  const { data: agent } = useFetchAgent();

  const { handleDownloadJson } = useDownloadOutput(logs);
  const { navigateToDataflowResult } = useNavigatePage();

  return (
    <Sheet open onOpenChange={hideModal} modal={false}>
      <SheetContent
        className={cn('top-20 h-auto flex flex-col p-0 gap-0')}
        onInteractOutside={(e) => e.preventDefault()}
      >
        <SheetHeader className="p-5">
          <SheetTitle className="flex items-center gap-2.5">
            <Logs className="size-4" /> {t('flow.log')}
            {isCompleted && (
              <Button
                variant={'ghost'}
                onClick={navigateToDataflowResult({
                  id: messageId, // 'log_id',
                  [PipelineResultSearchParams.AgentId]: id, // 'agent_id',
                  [PipelineResultSearchParams.DocumentId]: uploadedFileData?.id, //'doc_id',
                  [PipelineResultSearchParams.AgentTitle]: agent.title, //'title',
                  [PipelineResultSearchParams.IsReadOnly]: 'true',
                  [PipelineResultSearchParams.Type]: 'dataflow',
                  [PipelineResultSearchParams.CreatedBy]:
                    uploadedFileData?.created_by,
                  [PipelineResultSearchParams.DocumentExtension]:
                    uploadedFileData?.extension,
                })}
              >
                {t('flow.viewResult')} <ArrowUpRight />
              </Button>
            )}
          </SheetTitle>
        </SheetHeader>
        <section className="flex-1 overflow-auto px-5 pt-5">
          {isLogEmpty ? (
            <SkeletonCard className="mt-2" />
          ) : (
            <DataflowTimeline traceList={logs}></DataflowTimeline>
          )}
        </section>
        <div className="px-5 pb-5">
          {isParsing ? (
            <Button
              className="w-full mt-8 bg-state-error/10 text-state-error hover:bg-state-error hover:text-bg-base"
              onClick={handleCancel}
            >
              <CirclePause /> {t('flow.cancel')}
            </Button>
          ) : (
            <Button
              onClick={handleDownloadJson}
              disabled={isEndOutputEmpty(logs)}
              className="w-full mt-8 bg-accent-primary-5 text-text-secondary hover:bg-accent-primary-5  hover:text-accent-primary hover:border-accent-primary hover:border"
            >
              <SquareArrowOutUpRight />
              {t('flow.exportJson')}
            </Button>
          )}
        </div>
      </SheetContent>
    </Sheet>
  );
}

```

## Overview

**Imports** (15 total):
```typescript
import { SkeletonCard } from '@/components/skeleton-card';
import { Button } from '@/components/ui/button';
import {
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useFetchAgent } from '@/hooks/use-agent-request';
import { IModalProps } from '@/interfaces/common';
import { cn } from '@/lib/utils';
import { PipelineResultSearchParams } from '@/pages/dataflow-result/constant';
import {
import { useTranslation } from 'react-i18next';
import 'react18-json-view/src/style.css';
import { useParams } from 'umi';
import {
import { UseFetchLogReturnType } from '../hooks/use-fetch-pipeline-log';
import { DataflowTimeline } from './dataflow-timeline';
```

**Type Definitions** (1): LogSheetProps

**Functions/Constants** (1): PipelineLogSheet


## Detailed Component Walkthrough

### `PipelineLogSheet`
**Type**: Function/Component
**Parameters**: `{
  hideModal,
  isParsing,
  logs,
  handleCancel,
  isCompleted,
  isLogEmpty,
  messageId,
  uploadedFileData,
}: LogSheetProps`


## Dependencies and Relationships

**External Dependencies** (9): @/components/skeleton-card, @/components/ui/button, @/hooks/logic-hooks/navigate-hooks, @/hooks/use-agent-request, @/interfaces/common, @/lib/utils, @/pages/dataflow-result/constant, react-i18next, umi
**Relative Imports** (2): ../hooks/use-fetch-pipeline-log, ./dataflow-timeline

**Related Files in `web/src/pages/agent/pipeline-log-sheet/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`