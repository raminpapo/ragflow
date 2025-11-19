# File Documentation: create-file-modal.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-file/create-file-modal.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,144 bytes (1.12 KB)
- **Lines**: 50
- **Words**: 107
- **Characters**: 1,144
- **Last Modified**: 2025-11-19T02:13:24.527585
- **Extension**: `.tsx`

## Original Source

```tsx
import { IModalManagerChildrenProps } from '@/components/modal-manager';
import { Form, Input, Modal } from 'antd';
import React from 'react';

type FieldType = {
  name?: string;
};

interface IProps extends Omit<IModalManagerChildrenProps, 'showModal'> {
  loading: boolean;
  onOk: (name: string) => void;
  showModal?(): void;
}

const FileCreatingModal: React.FC<IProps> = ({ visible, hideModal, onOk }) => {
  const [form] = Form.useForm();

  const handleOk = async () => {
    const values = await form.validateFields();
    onOk(values.name);
  };

  return (
    <Modal
      title="File Name"
      open={visible}
      onOk={handleOk}
      onCancel={hideModal}
    >
      <Form
        form={form}
        name="validateOnly"
        labelCol={{ span: 4 }}
        wrapperCol={{ span: 20 }}
        style={{ maxWidth: 600 }}
        autoComplete="off"
      >
        <Form.Item<FieldType>
          label="File Name"
          name="name"
          rules={[{ required: true, message: 'Please input name!' }]}
        >
          <Input />
        </Form.Item>
      </Form>
    </Modal>
  );
};
export default FileCreatingModal;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-file/create-file-modal.tsx`.

## Structure Analysis

**Exports** (1): FileCreatingModal
**Imports** (3): @/components/modal-manager, antd, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/modal-manager`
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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-file/create-file-modal.tsx`, `web/src/pages/add-knowledge/components/knowledge-file/create-file-modal.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [create-file-modal.tsx_kw.md](./create-file-modal.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.311721*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
