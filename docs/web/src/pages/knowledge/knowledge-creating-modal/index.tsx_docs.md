# Documentation: index.tsx

**Path**: `web/src/pages/knowledge/knowledge-creating-modal/index.tsx`  
**Lines**: 64  
**Size**: 1444 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { IModalManagerChildrenProps } from '@/components/modal-manager';
import { Form, Input, Modal } from 'antd';
import { useTranslation } from 'react-i18next';

type FieldType = {
  name?: string;
};

interface IProps extends Omit<IModalManagerChildrenProps, 'showModal'> {
  loading: boolean;
  onOk: (name: string) => void;
}

const KnowledgeCreatingModal = ({
  visible,
  hideModal,
  loading,
  onOk,
}: IProps) => {
  const [form] = Form.useForm();

  const { t } = useTranslation('translation', { keyPrefix: 'knowledgeList' });

  const handleOk = async () => {
    const ret = await form.validateFields();
    onOk(ret.name);
  };

  const handleKeyDown = async (e) => {
    if (e.key === 'Enter') {
      await handleOk();
    }
  };

  return (
    <Modal
      title={t('createKnowledgeBase')}
      open={visible}
      onOk={handleOk}
      onCancel={hideModal}
      okButtonProps={{ loading }}
    >
      <Form
        name="Create"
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
          <Input placeholder={t('namePlaceholder')} onKeyDown={handleKeyDown} />
        </Form.Item>
      </Form>
    </Modal>
  );
};

export default KnowledgeCreatingModal;

```

## Overview

**Imports** (3 total):
```typescript
import { IModalManagerChildrenProps } from '@/components/modal-manager';
import { Form, Input, Modal } from 'antd';
import { useTranslation } from 'react-i18next';
```

**Interfaces** (1): IProps

**Type Definitions** (1): FieldType

**Functions/Constants** (4): KnowledgeCreatingModal, handleOk, ret, handleKeyDown


## Detailed Component Walkthrough

### `KnowledgeCreatingModal`
**Type**: Function/Component
**Parameters**: `{
  visible,
  hideModal,
  loading,
  onOk,
}: IProps`


## Dependencies and Relationships

**External Dependencies** (3): @/components/modal-manager, antd, react-i18next

**Related Files in `web/src/pages/knowledge/knowledge-creating-modal/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`