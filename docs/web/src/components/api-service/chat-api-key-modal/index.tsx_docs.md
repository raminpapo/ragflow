# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/components/api-service/chat-api-key-modal/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,006 bytes (1.96 KB)
- **Lines**: 76
- **Words**: 170
- **Characters**: 2,006
- **Last Modified**: 2025-11-19T02:13:24.391584
- **Extension**: `.tsx`

## Original Source

```tsx
import CopyToClipboard from '@/components/copy-to-clipboard';
import { useTranslate } from '@/hooks/common-hooks';
import { IModalProps } from '@/interfaces/common';
import { IToken } from '@/interfaces/database/chat';
import { formatDate } from '@/utils/date';
import { DeleteOutlined } from '@ant-design/icons';
import type { TableProps } from 'antd';
import { Button, Modal, Space, Table } from 'antd';
import { useOperateApiKey } from '../hooks';

const ChatApiKeyModal = ({
  dialogId,
  hideModal,
  idKey,
}: IModalProps<any> & { dialogId?: string; idKey: string }) => {
  const { createToken, removeToken, tokenList, listLoading, creatingLoading } =
    useOperateApiKey(idKey, dialogId);
  const { t } = useTranslate('chat');

  const columns: TableProps<IToken>['columns'] = [
    {
      title: 'Token',
      dataIndex: 'token',
      key: 'token',
      render: (text) => <a>{text}</a>,
    },
    {
      title: t('created'),
      dataIndex: 'create_date',
      key: 'create_date',
      render: (text) => formatDate(text),
    },
    {
      title: t('action'),
      key: 'action',
      render: (_, record) => (
        <Space size="middle">
          <CopyToClipboard text={record.token}></CopyToClipboard>
          <DeleteOutlined onClick={() => removeToken(record.token)} />
        </Space>
      ),
    },
  ];

  return (
    <>
      <Modal
        title={t('apiKey')}
        open
        onCancel={hideModal}
        cancelButtonProps={{ style: { display: 'none' } }}
        style={{ top: 300 }}
        onOk={hideModal}
        width={'50vw'}
      >
        <Table
          columns={columns}
          dataSource={tokenList}
          rowKey={'token'}
          loading={listLoading}
          pagination={false}
        />
        <Button
          onClick={createToken}
          loading={creatingLoading}
          disabled={tokenList?.length > 0}
        >
          {t('createNewKey')}
        </Button>
      </Modal>
    </>
  );
};

export default ChatApiKeyModal;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/api-service/chat-api-key-modal/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ChatApiKeyModal
**Imports** (9): @/components/copy-to-clipboard, @/hooks/common-hooks, @/interfaces/common, @/interfaces/database/chat, @/utils/date, @ant-design/icons, antd, antd, ../hooks

## Detailed Component Breakdown

### Component/Function: `ChatApiKeyModal`


## Dependencies & Imports

- `../hooks`
- `@/components/copy-to-clipboard`
- `@/hooks/common-hooks`
- `@/interfaces/common`
- `@/interfaces/database/chat`
- `@/utils/date`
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

- Potential test files: `web/src/components/api-service/chat-api-key-modal/index.tsx`, `web/src/components/api-service/chat-api-key-modal/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.874341*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
