# Documentation: web-crawl-modal.tsx

**Path**: `web/src/pages/add-knowledge/components/knowledge-file/web-crawl-modal.tsx`  
**Lines**: 68  
**Size**: 1854 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (4 total):
```typescript
import { IModalManagerChildrenProps } from '@/components/modal-manager';
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Input, Modal } from 'antd';
import React from 'react';
```

**Interfaces** (1): IProps

**React Components** (1): WebCrawlModal

**Functions/Constants** (3): WebCrawlModal, handleOk, values


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (4): @/components/modal-manager, @/hooks/common-hooks, antd, react

**Related Files in `web/src/pages/add-knowledge/components/knowledge-file/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_web-crawl-modal.tsx`, `web-crawl-modal_test.tsx`