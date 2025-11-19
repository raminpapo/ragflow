# Documentation: feedback-modal.tsx

**Path**: `web/src/components/next-message-item/feedback-modal.tsx`  
**Lines**: 52  
**Size**: 1213 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Form, Input, Modal } from 'antd';

import { IModalProps } from '@/interfaces/common';
import { IFeedbackRequestBody } from '@/interfaces/request/chat';
import { useCallback } from 'react';

type FieldType = {
  feedback?: string;
};

const FeedbackModal = ({
  visible,
  hideModal,
  onOk,
  loading,
}: IModalProps<IFeedbackRequestBody>) => {
  const [form] = Form.useForm();

  const handleOk = useCallback(async () => {
    const ret = await form.validateFields();
    return onOk?.({ thumbup: false, feedback: ret.feedback });
  }, [onOk, form]);

  return (
    <Modal
      title="Feedback"
      open={visible}
      onOk={handleOk}
      onCancel={hideModal}
      confirmLoading={loading}
    >
      <Form
        name="basic"
        labelCol={{ span: 0 }}
        wrapperCol={{ span: 24 }}
        style={{ maxWidth: 600 }}
        autoComplete="off"
        form={form}
      >
        <Form.Item<FieldType>
          name="feedback"
          rules={[{ required: true, message: 'Please input your feedback!' }]}
        >
          <Input.TextArea rows={8} placeholder="Please input your feedback!" />
        </Form.Item>
      </Form>
    </Modal>
  );
};

export default FeedbackModal;

```

## Overview

**Imports** (4 total):
```typescript
import { Form, Input, Modal } from 'antd';
import { IModalProps } from '@/interfaces/common';
import { IFeedbackRequestBody } from '@/interfaces/request/chat';
import { useCallback } from 'react';
```

**Type Definitions** (1): FieldType

**Functions/Constants** (3): FeedbackModal, handleOk, ret


## Detailed Component Walkthrough

### `FeedbackModal`
**Type**: Function/Component
**Parameters**: `{
  visible,
  hideModal,
  onOk,
  loading,
}: IModalProps<IFeedbackRequestBody>`


## Dependencies and Relationships

**External Dependencies** (4): antd, @/interfaces/common, @/interfaces/request/chat, react

**Related Files in `web/src/components/next-message-item/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_feedback-modal.tsx`, `feedback-modal_test.tsx`