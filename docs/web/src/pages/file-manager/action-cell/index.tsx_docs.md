# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/file-manager/action-cell/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,832 bytes (3.74 KB)
- **Lines**: 142
- **Words**: 283
- **Characters**: 3,832
- **Last Modified**: 2025-11-19T02:13:24.762588
- **Extension**: `.tsx`

## Original Source

```tsx
import NewDocumentLink from '@/components/new-document-link';
import { useTranslate } from '@/hooks/common-hooks';
import { useDownloadFile } from '@/hooks/file-manager-hooks';
import { IFile } from '@/interfaces/database/file-manager';
import {
  getExtension,
  isSupportedPreviewDocumentType,
} from '@/utils/document-util';
import {
  DownloadOutlined,
  EditOutlined,
  EyeOutlined,
  LinkOutlined,
} from '@ant-design/icons';
import { Button, Space, Tooltip } from 'antd';
import { FolderInput, Trash2 } from 'lucide-react';
import { useHandleDeleteFile } from '../hooks';

interface IProps {
  record: IFile;
  setCurrentRecord: (record: any) => void;
  showRenameModal: (record: IFile) => void;
  showMoveFileModal: (ids: string[]) => void;
  showConnectToKnowledgeModal: (record: IFile) => void;
  setSelectedRowKeys(keys: string[]): void;
}

const ActionCell = ({
  record,
  setCurrentRecord,
  showRenameModal,
  showConnectToKnowledgeModal,
  setSelectedRowKeys,
  showMoveFileModal,
}: IProps) => {
  const documentId = record.id;
  const beingUsed = false;
  const { t } = useTranslate('fileManager');
  const { handleRemoveFile } = useHandleDeleteFile(
    [documentId],
    setSelectedRowKeys,
  );
  const { downloadFile, loading } = useDownloadFile();
  const extension = getExtension(record.name);
  const isKnowledgeBase = record.source_type === 'knowledgebase';

  const onDownloadDocument = () => {
    downloadFile({
      id: documentId,
      filename: record.name,
    });
  };

  const setRecord = () => {
    setCurrentRecord(record);
  };

  const onShowRenameModal = () => {
    setRecord();
    showRenameModal(record);
  };

  const onShowConnectToKnowledgeModal = () => {
    showConnectToKnowledgeModal(record);
  };

  const onShowMoveFileModal = () => {
    showMoveFileModal([documentId]);
  };

  return (
    <Space size={0}>
      {isKnowledgeBase || (
        <Tooltip title={t('addToKnowledge')}>
          <Button type="text" onClick={onShowConnectToKnowledgeModal}>
            <LinkOutlined size={20} />
          </Button>
        </Tooltip>
      )}

      {isKnowledgeBase || (
        <Tooltip title={t('rename', { keyPrefix: 'common' })}>
          <Button type="text" disabled={beingUsed} onClick={onShowRenameModal}>
            <EditOutlined size={20} />
          </Button>
        </Tooltip>
      )}
      {isKnowledgeBase || (
        <Tooltip title={t('move', { keyPrefix: 'common' })}>
          <Button
            type="text"
            disabled={beingUsed}
            onClick={onShowMoveFileModal}
            className="flex items-end"
          >
            <FolderInput className="size-4" />
          </Button>
        </Tooltip>
      )}
      {isKnowledgeBase || (
        <Tooltip title={t('delete', { keyPrefix: 'common' })}>
          <Button
            type="text"
            disabled={beingUsed}
            onClick={handleRemoveFile}
            className="flex items-end"
          >
            <Trash2 className="size-4" />
          </Button>
        </Tooltip>
      )}
      {record.type !== 'folder' && (
        <Tooltip title={t('download', { keyPrefix: 'common' })}>
          <Button
            type="text"
            disabled={beingUsed}
            loading={loading}
            onClick={onDownloadDocument}
          >
            <DownloadOutlined size={20} />
          </Button>
        </Tooltip>
      )}
      {isSupportedPreviewDocumentType(extension) && (
        <NewDocumentLink
          documentId={documentId}
          documentName={record.name}
          color="black"
        >
          <Tooltip title={t('preview')}>
            <Button type="text">
              <EyeOutlined size={20} />
            </Button>
          </Tooltip>
        </NewDocumentLink>
      )}
    </Space>
  );
};

export default ActionCell;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/file-manager/action-cell/index.tsx`.

Contains 0 class(es) and approximately 6 function(s).

## Structure Analysis

**Exports** (1): ActionCell
**Imports** (7): @/components/new-document-link, @/hooks/common-hooks, @/hooks/file-manager-hooks, @/interfaces/database/file-manager, antd, lucide-react, ../hooks

## Detailed Component Breakdown

### Component/Function: `ActionCell`


## Dependencies & Imports

- `../hooks`
- `@/components/new-document-link`
- `@/hooks/common-hooks`
- `@/hooks/file-manager-hooks`
- `@/interfaces/database/file-manager`
- `antd`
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

- Potential test files: `web/src/pages/file-manager/action-cell/index.tsx`, `web/src/pages/file-manager/action-cell/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

16 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.583075*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
