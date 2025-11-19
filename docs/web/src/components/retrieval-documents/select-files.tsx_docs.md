# File Documentation: select-files.tsx

## File Metadata
- **Path**: `web/src/components/retrieval-documents/select-files.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,143 bytes (2.09 KB)
- **Lines**: 80
- **Words**: 173
- **Characters**: 2,143
- **Last Modified**: 2025-11-19T02:13:24.462584
- **Extension**: `.tsx`

## Original Source

```tsx
import NewDocumentLink from '@/components/new-document-link';
import { useTranslate } from '@/hooks/common-hooks';
import {
  useAllTestingResult,
  useSelectTestingResult,
} from '@/hooks/knowledge-hooks';
import { ITestingDocument } from '@/interfaces/database/knowledge';
import { EyeOutlined } from '@ant-design/icons';
import { Button, Table, TableProps, Tooltip } from 'antd';

interface IProps {
  handleTesting: (ids: string[]) => void;
  setSelectedDocumentIds: (ids: string[]) => void;
}

const SelectFiles = ({ setSelectedDocumentIds, handleTesting }: IProps) => {
  const { documents } = useSelectTestingResult();
  const { documents: documentsAll } = useAllTestingResult();
  const useDocuments =
    documentsAll?.length > documents?.length ? documentsAll : documents;
  const { t } = useTranslate('fileManager');

  const columns: TableProps<ITestingDocument>['columns'] = [
    {
      title: 'Name',
      dataIndex: 'doc_name',
      key: 'doc_name',
      render: (text) => <p>{text}</p>,
    },

    {
      title: 'Hits',
      dataIndex: 'count',
      key: 'count',
      width: 80,
    },
    {
      title: 'View',
      key: 'view',
      width: 50,
      render: (_, { doc_id, doc_name }) => (
        <NewDocumentLink
          documentName={doc_name}
          documentId={doc_id}
          prefix="document"
        >
          <Tooltip title={t('preview')}>
            <Button type="text">
              <EyeOutlined size={20} />
            </Button>
          </Tooltip>
        </NewDocumentLink>
      ),
    },
  ];

  const rowSelection = {
    onChange: (selectedRowKeys: React.Key[]) => {
      handleTesting(selectedRowKeys as string[]);
      setSelectedDocumentIds(selectedRowKeys as string[]);
    },
    getCheckboxProps: (record: ITestingDocument) => ({
      disabled: record.doc_name === 'Disabled User', // Column configuration not to be checked
      name: record.doc_name,
    }),
  };

  return (
    <Table
      columns={columns}
      dataSource={useDocuments}
      showHeader={false}
      rowSelection={rowSelection}
      rowKey={'doc_id'}
    />
  );
};

export default SelectFiles;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/retrieval-documents/select-files.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): SelectFiles
**Imports** (5): @/components/new-document-link, @/hooks/common-hooks, @/interfaces/database/knowledge, @ant-design/icons, antd

## Detailed Component Breakdown

### Component/Function: `SelectFiles`


## Dependencies & Imports

- `@/components/new-document-link`
- `@/hooks/common-hooks`
- `@/interfaces/database/knowledge`
- `@ant-design/icons`
- `antd`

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

- Potential test files: `web/src/components/retrieval-documents/select-files.tsx`, `web/src/components/retrieval-documents/select-files.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [select-files.tsx_kw.md](./select-files.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.486445*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
