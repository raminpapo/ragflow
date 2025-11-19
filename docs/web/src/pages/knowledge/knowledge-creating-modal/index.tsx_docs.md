# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/knowledge/knowledge-creating-modal/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,444 bytes (1.41 KB)
- **Lines**: 64
- **Words**: 127
- **Characters**: 1,444
- **Last Modified**: 2025-11-19T02:13:24.776588
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/knowledge/knowledge-creating-modal/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): KnowledgeCreatingModal
**Imports** (3): @/components/modal-manager, antd, react-i18next

## Detailed Component Breakdown

### Component/Function: `KnowledgeCreatingModal`


## Dependencies & Imports

- `@/components/modal-manager`
- `antd`
- `react-i18next`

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

- Potential test files: `web/src/pages/knowledge/knowledge-creating-modal/index.tsx`, `web/src/pages/knowledge/knowledge-creating-modal/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.732739*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
