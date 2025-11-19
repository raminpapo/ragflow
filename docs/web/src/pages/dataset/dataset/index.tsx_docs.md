# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/dataset/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 4,636 bytes (4.53 KB)
- **Lines**: 144
- **Words**: 322
- **Characters**: 4,636
- **Last Modified**: 2025-11-19T02:13:24.744588
- **Extension**: `.tsx`

## Original Source

```tsx
import { BulkOperateBar } from '@/components/bulk-operate-bar';
import { FileUploadDialog } from '@/components/file-upload-dialog';
import ListFilterBar from '@/components/list-filter-bar';
import { RenameDialog } from '@/components/rename-dialog';
import { Button } from '@/components/ui/button';
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu';
import { useRowSelection } from '@/hooks/logic-hooks/use-row-selection';
import { useFetchDocumentList } from '@/hooks/use-document-request';
import { useFetchKnowledgeBaseConfiguration } from '@/hooks/use-knowledge-request';
import { Upload } from 'lucide-react';
import { useMemo } from 'react';
import { useTranslation } from 'react-i18next';
import { DatasetTable } from './dataset-table';
import Generate from './generate-button/generate';
import { useBulkOperateDataset } from './use-bulk-operate-dataset';
import { useCreateEmptyDocument } from './use-create-empty-document';
import { useSelectDatasetFilters } from './use-select-filters';
import { useHandleUploadDocument } from './use-upload-document';

export default function Dataset() {
  const { t } = useTranslation();
  const {
    documentUploadVisible,
    hideDocumentUploadModal,
    showDocumentUploadModal,
    onDocumentUploadOk,
    documentUploadLoading,
  } = useHandleUploadDocument();

  const {
    searchString,
    documents,
    pagination,
    handleInputChange,
    setPagination,
    filterValue,
    handleFilterSubmit,
    loading,
  } = useFetchDocumentList();

  const refreshCount = useMemo(() => {
    return documents.findIndex((doc) => doc.run === '1') + documents.length;
  }, [documents]);

  const { data: dataSetData } = useFetchKnowledgeBaseConfiguration({
    refreshCount,
  });
  const { filters, onOpenChange } = useSelectDatasetFilters();

  const {
    createLoading,
    onCreateOk,
    createVisible,
    hideCreateModal,
    showCreateModal,
  } = useCreateEmptyDocument();

  const { rowSelection, rowSelectionIsEmpty, setRowSelection, selectedCount } =
    useRowSelection();

  const { list } = useBulkOperateDataset({
    documents,
    rowSelection,
    setRowSelection,
  });
  return (
    <>
      <div className="absolute top-4 right-5">
        <Generate disabled={!(dataSetData.chunk_num > 0)} />
      </div>
      <section className="p-5 min-w-[880px]">
        <ListFilterBar
          title="Dataset"
          onSearchChange={handleInputChange}
          searchString={searchString}
          value={filterValue}
          onChange={handleFilterSubmit}
          onOpenChange={onOpenChange}
          filters={filters}
          leftPanel={
            <div className="items-start">
              <div className="pb-1">{t('knowledgeDetails.subbarFiles')}</div>
              <div className="text-text-secondary text-sm">
                {t('knowledgeDetails.datasetDescription')}
              </div>
            </div>
          }
        >
          <DropdownMenu>
            <DropdownMenuTrigger asChild>
              <Button size={'sm'}>
                <Upload />
                {t('knowledgeDetails.addFile')}
              </Button>
            </DropdownMenuTrigger>
            <DropdownMenuContent className="w-56">
              <DropdownMenuItem onClick={showDocumentUploadModal}>
                {t('fileManager.uploadFile')}
              </DropdownMenuItem>
              <DropdownMenuSeparator />
              <DropdownMenuItem onClick={showCreateModal}>
                {t('knowledgeDetails.emptyFiles')}
              </DropdownMenuItem>
            </DropdownMenuContent>
          </DropdownMenu>
        </ListFilterBar>
        {rowSelectionIsEmpty || (
          <BulkOperateBar list={list} count={selectedCount}></BulkOperateBar>
        )}
        <DatasetTable
          documents={documents}
          pagination={pagination}
          setPagination={setPagination}
          rowSelection={rowSelection}
          setRowSelection={setRowSelection}
          loading={loading}
        ></DatasetTable>
        {documentUploadVisible && (
          <FileUploadDialog
            hideModal={hideDocumentUploadModal}
            onOk={onDocumentUploadOk}
            loading={documentUploadLoading}
            showParseOnCreation
          ></FileUploadDialog>
        )}
        {createVisible && (
          <RenameDialog
            hideModal={hideCreateModal}
            onOk={onCreateOk}
            loading={createLoading}
            title={'File Name'}
          ></RenameDialog>
        )}
      </section>
    </>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/dataset/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): Dataset
**Imports** (17): @/components/bulk-operate-bar, @/components/file-upload-dialog, @/components/list-filter-bar, @/components/rename-dialog, @/components/ui/button, @/hooks/logic-hooks/use-row-selection, @/hooks/use-document-request, @/hooks/use-knowledge-request, lucide-react, react, react-i18next, ./dataset-table, ./generate-button/generate, ./use-bulk-operate-dataset, ./use-create-empty-document, ./use-select-filters, ./use-upload-document

## Detailed Component Breakdown

### Component/Function: `Dataset`


## Dependencies & Imports

- `./dataset-table`
- `./generate-button/generate`
- `./use-bulk-operate-dataset`
- `./use-create-empty-document`
- `./use-select-filters`
- `./use-upload-document`
- `@/components/bulk-operate-bar`
- `@/components/file-upload-dialog`
- `@/components/list-filter-bar`
- `@/components/rename-dialog`
- `@/components/ui/button`
- `@/hooks/logic-hooks/use-row-selection`
- `@/hooks/use-document-request`
- `@/hooks/use-knowledge-request`
- `lucide-react`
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

- Potential test files: `web/src/pages/dataset/dataset/index.tsx`, `web/src/pages/dataset/dataset/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.418171*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
