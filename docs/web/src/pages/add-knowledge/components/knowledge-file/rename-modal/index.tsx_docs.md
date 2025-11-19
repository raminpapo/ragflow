# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-file/rename-modal/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,678 bytes (1.64 KB)
- **Lines**: 76
- **Words**: 150
- **Characters**: 1,678
- **Last Modified**: 2025-11-19T02:13:24.532585
- **Extension**: `.tsx`

## Original Source

```tsx
import { IModalManagerChildrenProps } from '@/components/modal-manager';
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Input, Modal } from 'antd';
import { useEffect } from 'react';

interface IProps extends Omit<IModalManagerChildrenProps, 'showModal'> {
  loading: boolean;
  initialName: string;
  onOk: (name: string) => void;
  showModal?(): void;
}

const RenameModal = ({
  visible,
  onOk,
  loading,
  initialName,
  hideModal,
}: IProps) => {
  const [form] = Form.useForm();
  const { t } = useTranslate('common');
  type FieldType = {
    name?: string;
  };

  const handleOk = async () => {
    const ret = await form.validateFields();
    onOk(ret.name);
  };

  const onFinish = (values: any) => {
    console.log('Success:', values);
  };

  const onFinishFailed = (errorInfo: any) => {
    console.log('Failed:', errorInfo);
  };

  useEffect(() => {
    if (visible) {
      form.setFieldValue('name', initialName);
    }
  }, [initialName, form, visible]);

  return (
    <Modal
      title={t('rename')}
      open={visible}
      onOk={handleOk}
      onCancel={hideModal}
      okButtonProps={{ loading }}
    >
      <Form
        name="basic"
        labelCol={{ span: 4 }}
        wrapperCol={{ span: 20 }}
        style={{ maxWidth: 600 }}
        onFinish={onFinish}
        onFinishFailed={onFinishFailed}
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

export default RenameModal;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-file/rename-modal/index.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (1): RenameModal
**Imports** (4): @/components/modal-manager, @/hooks/common-hooks, antd, react

## Detailed Component Breakdown

### Component/Function: `RenameModal`


## Dependencies & Imports

- `@/components/modal-manager`
- `@/hooks/common-hooks`
- `antd`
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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-file/rename-modal/index.tsx`, `web/src/pages/add-knowledge/components/knowledge-file/rename-modal/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.347921*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
