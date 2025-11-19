# Documentation: parsing-status-cell.tsx

**Path**: `web/src/pages/dataset/dataset/parsing-status-cell.tsx`  
**Lines**: 181  
**Size**: 5838 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { ConfirmDeleteDialog } from '@/components/confirm-delete-dialog';
import { IconFontFill } from '@/components/icon-font';
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu';
import { Progress } from '@/components/ui/progress';
import { Separator } from '@/components/ui/separator';
import {
  Tooltip,
  TooltipContent,
  TooltipTrigger,
} from '@/components/ui/tooltip';
import { IDocumentInfo } from '@/interfaces/database/document';
import { CircleX } from 'lucide-react';
import { useCallback, useMemo } from 'react';
import { useTranslation } from 'react-i18next';
import { DocumentType, RunningStatus } from './constant';
import { ParsingCard } from './parsing-card';
import { UseChangeDocumentParserShowType } from './use-change-document-parser';
import { useHandleRunDocumentByIds } from './use-run-document';
import { UseSaveMetaShowType } from './use-save-meta';
import { isParserRunning } from './utils';
const IconMap = {
  [RunningStatus.UNSTART]: (
    <IconFontFill name="play" className="text-accent-primary" />
  ),
  [RunningStatus.RUNNING]: (
    <CircleX size={14} color="rgba(var(--state-error))" />
  ),
  [RunningStatus.CANCEL]: (
    <IconFontFill name="reparse" className="text-accent-primary" />
  ),
  [RunningStatus.DONE]: (
    <IconFontFill name="reparse" className="text-accent-primary" />
  ),
  [RunningStatus.FAIL]: (
    <IconFontFill name="reparse" className="text-accent-primary" />
  ),
};

export function ParsingStatusCell({
  record,
  showChangeParserModal,
  showSetMetaModal,
  showLog,
}: {
  record: IDocumentInfo;
  showLog: (record: IDocumentInfo) => void;
} & UseChangeDocumentParserShowType &
  UseSaveMetaShowType) {
  const { t } = useTranslation();
  const {
    run,
    parser_id,
    pipeline_id,
    pipeline_name,
    progress,
    chunk_num,
    id,
  } = record;
  const operationIcon = IconMap[run];
  const p = Number((progress * 100).toFixed(2));
  const { handleRunDocumentByIds } = useHandleRunDocumentByIds(id);
  const isRunning = isParserRunning(run);
  const isZeroChunk = chunk_num === 0;

  const handleOperationIconClick =
    (shouldDelete: boolean = false) =>
    () => {
      handleRunDocumentByIds(record.id, isRunning, shouldDelete);
    };

  const handleShowChangeParserModal = useCallback(() => {
    showChangeParserModal(record);
  }, [record, showChangeParserModal]);

  const handleShowSetMetaModal = useCallback(() => {
    showSetMetaModal(record);
  }, [record, showSetMetaModal]);

  const showParse = useMemo(() => {
    return record.type !== DocumentType.Virtual;
  }, [record]);

  const handleShowLog = (record: IDocumentInfo) => {
    showLog(record);
  };
  return (
    <section className="flex gap-8 items-center">
      <div className="text-ellipsis w-[100px] flex items-center justify-between">
        <DropdownMenu>
          <DropdownMenuTrigger>
            <Tooltip>
              <TooltipTrigger asChild>
                <div className="border-none truncate max-w-32 cursor-pointer px-2 py-1 rounded-sm hover:bg-bg-card">
                  {pipeline_id
                    ? pipeline_name || pipeline_id
                    : parser_id === 'naive'
                      ? 'general'
                      : parser_id}
                </div>
              </TooltipTrigger>
              <TooltipContent>
                <p>
                  {pipeline_id
                    ? pipeline_name || pipeline_id
                    : parser_id === 'naive'
                      ? 'general'
                      : parser_id}
                </p>
              </TooltipContent>
            </Tooltip>
          </DropdownMenuTrigger>
          <DropdownMenuContent>
            <DropdownMenuItem onClick={handleShowChangeParserModal}>
              {t('knowledgeDetails.dataPipeline')}
            </DropdownMenuItem>
            <DropdownMenuItem onClick={handleShowSetMetaModal}>
              {t('knowledgeDetails.setMetaData')}
            </DropdownMenuItem>
          </DropdownMenuContent>
        </DropdownMenu>
      </div>

      {showParse && (
        <div className="flex items-center gap-3">
          <Separator orientation="vertical" className="h-2.5" />
          {!isParserRunning(run) && (
            <ConfirmDeleteDialog
              title={t(`knowledgeDetails.redo`, { chunkNum: chunk_num })}
              hidden={isZeroChunk || isRunning}
              onOk={handleOperationIconClick(true)}
              onCancel={handleOperationIconClick(false)}
            >
              <div
                className="cursor-pointer flex items-center gap-3"
                onClick={
                  isZeroChunk || isRunning
                    ? handleOperationIconClick(false)
                    : () => {}
                }
              >
                {!isParserRunning(run) && operationIcon}
              </div>
            </ConfirmDeleteDialog>
          )}
          {isParserRunning(run) ? (
            <>
              <div
                className="flex items-center gap-1 cursor-pointer"
                onClick={() => handleShowLog(record)}
              >
                <Progress value={p} className="h-1 flex-1 min-w-10" />
                {p}%
              </div>
              <div
                className="cursor-pointer flex items-center gap-3"
                onClick={
                  isZeroChunk || isRunning
                    ? handleOperationIconClick(false)
                    : () => {}
                }
              >
                {operationIcon}
              </div>
            </>
          ) : (
            <ParsingCard
              record={record}
              handleShowLog={handleShowLog}
            ></ParsingCard>
          )}
        </div>
      )}
    </section>
  );
}

```

## Overview

**Imports** (16 total):
```typescript
import { ConfirmDeleteDialog } from '@/components/confirm-delete-dialog';
import { IconFontFill } from '@/components/icon-font';
import {
import { Progress } from '@/components/ui/progress';
import { Separator } from '@/components/ui/separator';
import {
import { IDocumentInfo } from '@/interfaces/database/document';
import { CircleX } from 'lucide-react';
import { useCallback, useMemo } from 'react';
import { useTranslation } from 'react-i18next';
import { DocumentType, RunningStatus } from './constant';
import { ParsingCard } from './parsing-card';
import { UseChangeDocumentParserShowType } from './use-change-document-parser';
import { useHandleRunDocumentByIds } from './use-run-document';
import { UseSaveMetaShowType } from './use-save-meta';
... and 1 more imports
```

**Functions/Constants** (11): IconMap, ParsingStatusCell, operationIcon, p, isRunning, isZeroChunk, handleOperationIconClick, handleShowChangeParserModal, handleShowSetMetaModal, showParse, handleShowLog


## Detailed Component Walkthrough

### `ParsingStatusCell`
**Type**: Function/Component
**Parameters**: `{
  record,
  showChangeParserModal,
  showSetMetaModal,
  showLog,
}: {
  record: IDocumentInfo;
  showLog: (record: IDocumentInfo`

### `handleOperationIconClick`
**Type**: Function/Component
**Parameters**: `shouldDelete: boolean = false`

### `handleShowLog`
**Type**: Function/Component
**Parameters**: `record: IDocumentInfo`


## Dependencies and Relationships

**External Dependencies** (8): @/components/confirm-delete-dialog, @/components/icon-font, @/components/ui/progress, @/components/ui/separator, @/interfaces/database/document, lucide-react, react, react-i18next
**Relative Imports** (6): ./constant, ./parsing-card, ./use-change-document-parser, ./use-run-document, ./use-save-meta, ./utils

**Related Files in `web/src/pages/dataset/dataset/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_parsing-status-cell.tsx`, `parsing-status-cell_test.tsx`