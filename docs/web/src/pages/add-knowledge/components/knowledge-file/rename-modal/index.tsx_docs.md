# Documentation: index.tsx

**Path**: `web/src/pages/add-knowledge/components/knowledge-file/rename-modal/index.tsx`  
**Lines**: 76  
**Size**: 1678 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (4 total):
```typescript
import { IModalManagerChildrenProps } from '@/components/modal-manager';
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Input, Modal } from 'antd';
import { useEffect } from 'react';
```

**Interfaces** (1): IProps

**Type Definitions** (1): FieldType

**Functions/Constants** (5): RenameModal, handleOk, ret, onFinish, onFinishFailed


## Detailed Component Walkthrough

### `RenameModal`
**Type**: Function/Component
**Parameters**: `{
  visible,
  onOk,
  loading,
  initialName,
  hideModal,
}: IProps`

### `onFinish`
**Type**: Function/Component
**Parameters**: `values: any`

### `onFinishFailed`
**Type**: Function/Component
**Parameters**: `errorInfo: any`


## Dependencies and Relationships

**External Dependencies** (4): @/components/modal-manager, @/hooks/common-hooks, antd, react

**Related Files in `web/src/pages/add-knowledge/components/knowledge-file/rename-modal/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`