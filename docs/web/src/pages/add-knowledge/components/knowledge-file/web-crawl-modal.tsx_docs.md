# File Documentation: web-crawl-modal.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-file/web-crawl-modal.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,854 bytes (1.81 KB)
- **Lines**: 68
- **Words**: 172
- **Characters**: 1,854
- **Last Modified**: 2025-11-19T02:13:24.533585
- **Extension**: `.tsx`

## Original Source

```tsx
import { IModalManagerChildrenProps } from '@/components/modal-manager';
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Input, Modal } from 'antd';
import React from 'react';

interface IProps extends Omit<IModalManagerChildrenProps, 'showModal'> {
  loading: boolean;
  onOk: (name: string, url: string) => void;
  showModal?(): void;
}

const WebCrawlModal: React.FC<IProps> = ({ visible, hideModal, onOk }) => {
  const [form] = Form.useForm();
  const { t } = useTranslate('knowledgeDetails');
  const handleOk = async () => {
    const values = await form.validateFields();
    onOk(values.name, values.url);
  };

  return (
    <Modal
      title={t('webCrawl')}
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
        <Form.Item
          label="Name"
          name="name"
          rules={[
            { required: true, message: 'Please input name!' },
            {
              max: 10,
              message: 'The maximum length of name is 128 characters',
            },
          ]}
        >
          <Input placeholder="Document name" />
        </Form.Item>
        <Form.Item
          label="URL"
          name="url"
          rules={[
            { required: true, message: 'Please input url!' },
            {
              pattern: new RegExp(
                '(https?|ftp|file)://[-A-Za-z0-9+&@#/%?=~_|!:,.;]+[-A-Za-z0-9+&@#/%=~_|]',
              ),
              message: 'Please enter a valid URL!',
            },
          ]}
        >
          <Input placeholder="https://www.baidu.com" />
        </Form.Item>
      </Form>
    </Modal>
  );
};
export default WebCrawlModal;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-file/web-crawl-modal.tsx`.

## Structure Analysis

**Exports** (1): WebCrawlModal
**Imports** (4): @/components/modal-manager, @/hooks/common-hooks, antd, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-file/web-crawl-modal.tsx`, `web/src/pages/add-knowledge/components/knowledge-file/web-crawl-modal.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [web-crawl-modal.tsx_kw.md](./web-crawl-modal.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.357527*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
