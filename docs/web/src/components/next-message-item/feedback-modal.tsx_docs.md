# File Documentation: feedback-modal.tsx

## File Metadata
- **Path**: `web/src/components/next-message-item/feedback-modal.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,213 bytes (1.18 KB)
- **Lines**: 52
- **Words**: 112
- **Characters**: 1,213
- **Last Modified**: 2025-11-19T02:13:24.446584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/next-message-item/feedback-modal.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): FeedbackModal
**Imports** (4): antd, @/interfaces/common, @/interfaces/request/chat, react

## Detailed Component Breakdown

### Component/Function: `FeedbackModal`


## Dependencies & Imports

- `@/interfaces/common`
- `@/interfaces/request/chat`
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

- Potential test files: `web/src/components/next-message-item/feedback-modal.tsx`, `web/src/components/next-message-item/feedback-modal.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [feedback-modal.tsx_kw.md](./feedback-modal.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.341214*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
