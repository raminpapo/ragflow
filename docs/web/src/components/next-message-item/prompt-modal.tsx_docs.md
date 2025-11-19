# File Documentation: prompt-modal.tsx

## File Metadata
- **Path**: `web/src/components/next-message-item/prompt-modal.tsx`
- **Type**: TypeScript React Component
- **Size**: 719 bytes (0.70 KB)
- **Lines**: 31
- **Words**: 62
- **Characters**: 719
- **Last Modified**: 2025-11-19T02:13:24.447584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/next-message-item/prompt-modal.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): PromptModal
**Imports** (5): @/interfaces/common, @/interfaces/request/chat, antd, ../highlight-markdown, ../svg-icon

## Detailed Component Breakdown

### Component/Function: `PromptModal`


## Dependencies & Imports

- `../highlight-markdown`
- `../svg-icon`
- `@/interfaces/common`
- `@/interfaces/request/chat`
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

- Potential test files: `web/src/components/next-message-item/prompt-modal.tsx`, `web/src/components/next-message-item/prompt-modal.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [prompt-modal.tsx_kw.md](./prompt-modal.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.358199*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
