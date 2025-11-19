# Documentation: index.tsx

**Path**: `web/src/pages/file-manager/move-file-modal/index.tsx`  
**Lines**: 55  
**Size**: 1342 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { IModalManagerChildrenProps } from '@/components/modal-manager';
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Modal } from 'antd';
import AsyncTreeSelect from './async-tree-select';

interface IProps extends Omit<IModalManagerChildrenProps, 'showModal'> {
  loading: boolean;
  onOk: (id: string) => void;
}

const FileMovingModal = ({ visible, hideModal, loading, onOk }: IProps) => {
  const [form] = Form.useForm();
  const { t } = useTranslate('fileManager');

  type FieldType = {
    name?: string;
  };

  const handleOk = async () => {
    const ret = await form.validateFields();

    return onOk(ret.name);
  };

  return (
    <Modal
      title={t('move', { keyPrefix: 'common' })}
      open={visible}
      onOk={handleOk}
      onCancel={hideModal}
      okButtonProps={{ loading }}
      confirmLoading={loading}
      width={600}
    >
      <Form
        name="basic"
        labelCol={{ span: 6 }}
        wrapperCol={{ span: 18 }}
        autoComplete="off"
        form={form}
      >
        <Form.Item<FieldType>
          label={t('destinationFolder')}
          name="name"
          rules={[{ required: true, message: t('pleaseSelect') }]}
        >
          <AsyncTreeSelect></AsyncTreeSelect>
        </Form.Item>
      </Form>
    </Modal>
  );
};

export default FileMovingModal;

```

## Overview

**Imports** (4 total):
```typescript
import { IModalManagerChildrenProps } from '@/components/modal-manager';
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Modal } from 'antd';
import AsyncTreeSelect from './async-tree-select';
```

**Interfaces** (1): IProps

**Type Definitions** (1): FieldType

**Functions/Constants** (3): FileMovingModal, handleOk, ret


## Detailed Component Walkthrough

### `FileMovingModal`
**Type**: Function/Component
**Parameters**: `{ visible, hideModal, loading, onOk }: IProps`


## Dependencies and Relationships

**External Dependencies** (3): @/components/modal-manager, @/hooks/common-hooks, antd
**Relative Imports** (1): ./async-tree-select

**Related Files in `web/src/pages/file-manager/move-file-modal/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`