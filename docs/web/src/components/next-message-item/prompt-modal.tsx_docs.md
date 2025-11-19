# Documentation: prompt-modal.tsx

**Path**: `web/src/components/next-message-item/prompt-modal.tsx`  
**Lines**: 31  
**Size**: 719 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { IModalProps } from '@/interfaces/common';
import { IFeedbackRequestBody } from '@/interfaces/request/chat';
import { Modal, Space } from 'antd';
import HightLightMarkdown from '../highlight-markdown';
import SvgIcon from '../svg-icon';

const PromptModal = ({
  visible,
  hideModal,
  prompt,
}: IModalProps<IFeedbackRequestBody> & { prompt?: string }) => {
  return (
    <Modal
      title={
        <Space>
          <SvgIcon name={`prompt`} width={18}></SvgIcon>
          Prompt
        </Space>
      }
      width={'80%'}
      open={visible}
      onCancel={hideModal}
      footer={null}
    >
      <HightLightMarkdown>{prompt}</HightLightMarkdown>
    </Modal>
  );
};

export default PromptModal;

```

## Overview

**Imports** (5 total):
```typescript
import { IModalProps } from '@/interfaces/common';
import { IFeedbackRequestBody } from '@/interfaces/request/chat';
import { Modal, Space } from 'antd';
import HightLightMarkdown from '../highlight-markdown';
import SvgIcon from '../svg-icon';
```

**Functions/Constants** (1): PromptModal


## Detailed Component Walkthrough

### `PromptModal`
**Type**: Function/Component
**Parameters**: `{
  visible,
  hideModal,
  prompt,
}: IModalProps<IFeedbackRequestBody> & { prompt?: string }`


## Dependencies and Relationships

**External Dependencies** (3): @/interfaces/common, @/interfaces/request/chat, antd
**Relative Imports** (2): ../highlight-markdown, ../svg-icon

**Related Files in `web/src/components/next-message-item/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_prompt-modal.tsx`, `prompt-modal_test.tsx`