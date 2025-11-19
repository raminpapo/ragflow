# File Documentation: agent-log-detail-modal.tsx

## File Metadata
- **Path**: `web/src/pages/agents/agent-log-detail-modal.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,397 bytes (2.34 KB)
- **Lines**: 82
- **Words**: 203
- **Characters**: 2,397
- **Last Modified**: 2025-11-19T02:13:24.680587
- **Extension**: `.tsx`

## Original Source

```tsx
import MessageItem from '@/components/next-message-item';
import { Modal } from '@/components/ui/modal/modal';
import { useFetchAgent } from '@/hooks/use-agent-request';
import { useFetchUserInfo } from '@/hooks/user-setting-hooks';
import { IAgentLogMessage } from '@/interfaces/database/agent';
import { IReferenceObject, Message } from '@/interfaces/database/chat';
import { buildMessageUuidWithRole } from '@/utils/chat';
import React, { useMemo } from 'react';
import { IMessage } from '../chat/interface';

interface CustomModalProps {
  isOpen: boolean;
  onClose: () => void;
  message: IAgentLogMessage[];
  reference: IReferenceObject;
}

export const AgentLogDetailModal: React.FC<CustomModalProps> = ({
  isOpen,
  onClose,
  message: derivedMessages,
  reference,
}) => {
  const { data: userInfo } = useFetchUserInfo();
  const { data: canvasInfo } = useFetchAgent();

  const shortMessage = useMemo(() => {
    if (derivedMessages?.length) {
      const content = derivedMessages[0]?.content || '';

      const chineseCharCount = (content.match(/[\u4e00-\u9fa5]/g) || []).length;
      const totalLength = content.length;

      if (chineseCharCount > 0) {
        if (totalLength > 15) {
          return content.substring(0, 15) + '...';
        }
      } else {
        if (totalLength > 30) {
          return content.substring(0, 30) + '...';
        }
      }
      return content;
    } else {
      return '';
    }
  }, [derivedMessages]);

  return (
    <Modal
      open={isOpen}
      onCancel={onClose}
      showfooter={false}
      footer={null}
      title={shortMessage || ''}
      className="!w-[900px]"
    >
      <div className="flex items-start mb-4 flex-col gap-4 justify-start">
        <div className="w-full">
          {derivedMessages?.map((message, i) => {
            return (
              <MessageItem
                key={buildMessageUuidWithRole(
                  message as Partial<Message | IMessage>,
                )}
                nickname={userInfo.nickname}
                avatar={userInfo.avatar}
                avatarDialog={canvasInfo.avatar}
                item={message as IMessage}
                reference={reference}
                index={i}
                showLikeButton={false}
                showLog={false}
              ></MessageItem>
            );
          })}
        </div>
      </div>
    </Modal>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agents/agent-log-detail-modal.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): AgentLogDetailModal
**Imports** (9): @/components/next-message-item, @/components/ui/modal/modal, @/hooks/use-agent-request, @/hooks/user-setting-hooks, @/interfaces/database/agent, @/interfaces/database/chat, @/utils/chat, react, ../chat/interface

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../chat/interface`
- `@/components/next-message-item`
- `@/components/ui/modal/modal`
- `@/hooks/use-agent-request`
- `@/hooks/user-setting-hooks`
- `@/interfaces/database/agent`
- `@/interfaces/database/chat`
- `@/utils/chat`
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

- Potential test files: `web/src/pages/agents/agent-log-detail-modal.tsx`, `web/src/pages/agents/agent-log-detail-modal.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [agent-log-detail-modal.tsx_kw.md](./agent-log-detail-modal.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.770774*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
