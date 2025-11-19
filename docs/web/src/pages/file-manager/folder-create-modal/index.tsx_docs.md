# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/file-manager/folder-create-modal/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,289 bytes (1.26 KB)
- **Lines**: 54
- **Words**: 116
- **Characters**: 1,289
- **Last Modified**: 2025-11-19T02:13:24.764588
- **Extension**: `.tsx`

## Original Source

```tsx
import { IModalManagerChildrenProps } from '@/components/modal-manager';
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Input, Modal } from 'antd';

interface IProps extends Omit<IModalManagerChildrenProps, 'showModal'> {
  loading: boolean;
  onOk: (name: string) => void;
}

const FolderCreateModal = ({ visible, hideModal, loading, onOk }: IProps) => {
  const [form] = Form.useForm();
  const { t } = useTranslate('common');

  type FieldType = {
    name?: string;
  };

  const handleOk = async () => {
    const ret = await form.validateFields();

    return onOk(ret.name);
  };

  return (
    <Modal
      title={t('newFolder', { keyPrefix: 'fileManager' })}
      open={visible}
      onOk={handleOk}
      onCancel={hideModal}
      okButtonProps={{ loading }}
      confirmLoading={loading}
    >
      <Form
        name="basic"
        labelCol={{ span: 4 }}
        wrapperCol={{ span: 20 }}
        style={{ maxWidth: 600 }}
        autoComplete="off"
        form={form}
      >
        <Form.Item<FieldType>
          label={t('name')}
          name="name"
          rules={[{ required: true, message: t('namePlaceholder') }]}
        >
          <Input />
        </Form.Item>
      </Form>
    </Modal>
  );
};

export default FolderCreateModal;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/file-manager/folder-create-modal/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): FolderCreateModal
**Imports** (3): @/components/modal-manager, @/hooks/common-hooks, antd

## Detailed Component Breakdown

### Component/Function: `FolderCreateModal`


## Dependencies & Imports

- `@/components/modal-manager`
- `@/hooks/common-hooks`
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

- Potential test files: `web/src/pages/file-manager/folder-create-modal/index.tsx`, `web/src/pages/file-manager/folder-create-modal/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.592609*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
