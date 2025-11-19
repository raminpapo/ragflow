# File Documentation: dataset-action-cell.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/dataset/dataset-action-cell.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,599 bytes (3.51 KB)
- **Lines**: 119
- **Words**: 308
- **Characters**: 3,599
- **Last Modified**: 2025-11-19T02:13:24.742588
- **Extension**: `.tsx`

## Original Source

```tsx
import { ConfirmDeleteDialog } from '@/components/confirm-delete-dialog';
import { Button } from '@/components/ui/button';
import {
  HoverCard,
  HoverCardContent,
  HoverCardTrigger,
} from '@/components/ui/hover-card';
import { DocumentType } from '@/constants/knowledge';
import { useRemoveDocument } from '@/hooks/use-document-request';
import { IDocumentInfo } from '@/interfaces/database/document';
import { formatFileSize } from '@/utils/common-util';
import { formatDate } from '@/utils/date';
import { downloadDocument } from '@/utils/file-util';
import { Download, Eye, PenLine, Trash2 } from 'lucide-react';
import { useCallback } from 'react';
import { UseRenameDocumentShowType } from './use-rename-document';
import { isParserRunning } from './utils';

const Fields = ['name', 'size', 'type', 'create_time', 'update_time'];

const FunctionMap = {
  size: formatFileSize,
  create_time: formatDate,
  update_time: formatDate,
};

export function DatasetActionCell({
  record,
  showRenameModal,
}: { record: IDocumentInfo } & UseRenameDocumentShowType) {
  const { id, run, type } = record;
  const isRunning = isParserRunning(run);
  const isVirtualDocument = type === DocumentType.Virtual;

  const { removeDocument } = useRemoveDocument();

  const onDownloadDocument = useCallback(() => {
    downloadDocument({
      id,
      filename: record.name,
    });
  }, [id, record.name]);

  const handleRemove = useCallback(() => {
    removeDocument(id);
  }, [id, removeDocument]);

  const handleRename = useCallback(() => {
    showRenameModal(record);
  }, [record, showRenameModal]);

  return (
    <section className="flex gap-4 items-center text-text-sub-title-invert opacity-0 group-hover:opacity-100 transition-opacity">
      <Button
        variant="transparent"
        className="border-none hover:bg-bg-card text-text-primary"
        size={'sm'}
        disabled={isRunning}
        onClick={handleRename}
      >
        <PenLine />
      </Button>
      <HoverCard>
        <HoverCardTrigger>
          <Button
            variant="transparent"
            className="border-none hover:bg-bg-card text-text-primary"
            disabled={isRunning}
            size={'sm'}
          >
            <Eye />
          </Button>
        </HoverCardTrigger>
        <HoverCardContent className="w-[40vw] max-h-[40vh] overflow-auto">
          <ul className="space-y-2">
            {Object.entries(record)
              .filter(([key]) => Fields.some((x) => x === key))

              .map(([key, value], idx) => {
                return (
                  <li key={idx} className="flex gap-2">
                    {key}:
                    <div>
                      {key in FunctionMap
                        ? FunctionMap[key as keyof typeof FunctionMap](value)
                        : value}
                    </div>
                  </li>
                );
              })}
          </ul>
        </HoverCardContent>
      </HoverCard>

      {isVirtualDocument || (
        <Button
          variant="transparent"
          className="border-none hover:bg-bg-card text-text-primary"
          onClick={onDownloadDocument}
          disabled={isRunning}
          size={'sm'}
        >
          <Download />
        </Button>
      )}
      <ConfirmDeleteDialog onOk={handleRemove}>
        <Button
          variant="transparent"
          className="border-none hover:bg-bg-card text-text-primary"
          size={'sm'}
          disabled={isRunning}
        >
          <Trash2 />
        </Button>
      </ConfirmDeleteDialog>
    </section>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/dataset/dataset-action-cell.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): DatasetActionCell
**Imports** (12): @/components/confirm-delete-dialog, @/components/ui/button, @/constants/knowledge, @/hooks/use-document-request, @/interfaces/database/document, @/utils/common-util, @/utils/date, @/utils/file-util, lucide-react, react, ./use-rename-document, ./utils

## Detailed Component Breakdown

### Component/Function: `Fields`

### Component/Function: `FunctionMap`

### Component/Function: `DatasetActionCell`


## Dependencies & Imports

- `./use-rename-document`
- `./utils`
- `@/components/confirm-delete-dialog`
- `@/components/ui/button`
- `@/constants/knowledge`
- `@/hooks/use-document-request`
- `@/interfaces/database/document`
- `@/utils/common-util`
- `@/utils/date`
- `@/utils/file-util`
- `lucide-react`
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

- Potential test files: `web/src/pages/dataset/dataset/dataset-action-cell.tsx`, `web/src/pages/dataset/dataset/dataset-action-cell.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [dataset-action-cell.tsx_kw.md](./dataset-action-cell.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.394359*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
