# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/file-manager/move-file-modal/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,342 bytes (1.31 KB)
- **Lines**: 55
- **Words**: 121
- **Characters**: 1,342
- **Last Modified**: 2025-11-19T02:13:24.766588
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/file-manager/move-file-modal/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): FileMovingModal
**Imports** (4): @/components/modal-manager, @/hooks/common-hooks, antd, ./async-tree-select

## Detailed Component Breakdown

### Component/Function: `FileMovingModal`


## Dependencies & Imports

- `./async-tree-select`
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

- Potential test files: `web/src/pages/file-manager/move-file-modal/index.tsx`, `web/src/pages/file-manager/move-file-modal/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.608859*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
