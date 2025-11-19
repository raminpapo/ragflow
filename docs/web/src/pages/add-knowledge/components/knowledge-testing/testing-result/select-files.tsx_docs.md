# File Documentation: select-files.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-testing/testing-result/select-files.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,951 bytes (1.91 KB)
- **Lines**: 74
- **Words**: 160
- **Characters**: 1,951
- **Last Modified**: 2025-11-19T02:13:24.551585
- **Extension**: `.tsx`

## Original Source

```tsx
import NewDocumentLink from '@/components/new-document-link';
import { useTranslate } from '@/hooks/common-hooks';
import { useAllTestingResult } from '@/hooks/knowledge-hooks';
import { ITestingDocument } from '@/interfaces/database/knowledge';
import { EyeOutlined } from '@ant-design/icons';
import { Button, Table, TableProps, Tooltip } from 'antd';

interface IProps {
  handleTesting: (ids: string[]) => void;
  setSelectedDocumentIds: (ids: string[]) => void;
}

const SelectFiles = ({ setSelectedDocumentIds, handleTesting }: IProps) => {
  const { documents } = useAllTestingResult();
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
      setSelectedDocumentIds(selectedRowKeys as string[]);
      handleTesting(selectedRowKeys as string[]);
    },
    getCheckboxProps: (record: ITestingDocument) => ({
      disabled: record.doc_name === 'Disabled User', // Column configuration not to be checked
      name: record.doc_name,
    }),
  };

  return (
    <Table
      columns={columns}
      dataSource={documents}
      showHeader={false}
      rowSelection={rowSelection}
      rowKey={'doc_id'}
    />
  );
};

export default SelectFiles;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-testing/testing-result/select-files.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): SelectFiles
**Imports** (6): @/components/new-document-link, @/hooks/common-hooks, @/hooks/knowledge-hooks, @/interfaces/database/knowledge, @ant-design/icons, antd

## Detailed Component Breakdown

### Component/Function: `SelectFiles`


## Dependencies & Imports

- `@/components/new-document-link`
- `@/hooks/common-hooks`
- `@/hooks/knowledge-hooks`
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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-testing/testing-result/select-files.tsx`, `web/src/pages/add-knowledge/components/knowledge-testing/testing-result/select-files.tsx`

## Testing

This appears to be a test file with approximately 0 test case(s).

## Keywords Extracted

5 keywords identified. See [select-files.tsx_kw.md](./select-files.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.515843*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
