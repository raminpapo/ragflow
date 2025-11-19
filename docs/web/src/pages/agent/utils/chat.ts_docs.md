# Documentation: chat.ts

**Path**: `web/src/pages/agent/utils/chat.ts`  
**Lines**: 22  
**Size**: 727 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { MessageType } from '@/constants/chat';
import { IReference } from '@/interfaces/database/chat';
import { IMessage } from '@/pages/chat/interface';
import { isEmpty } from 'lodash';

export const buildAgentMessageItemReference = (
  conversation: { message: IMessage[]; reference: IReference[] },
  message: IMessage,
) => {
  const assistantMessages = conversation.message?.filter(
    (x) => x.role === MessageType.Assistant,
  );
  const referenceIndex = assistantMessages.findIndex(
    (x) => x.id === message.id,
  );
  const reference = !isEmpty(message?.reference)
    ? message?.reference
    : (conversation?.reference ?? [])[referenceIndex];

  return reference ?? { doc_aggs: [], chunks: [], total: 0 };
};

```

## Overview

**Imports** (4 total):
```typescript
import { MessageType } from '@/constants/chat';
import { IReference } from '@/interfaces/database/chat';
import { IMessage } from '@/pages/chat/interface';
import { isEmpty } from 'lodash';
```

**Functions/Constants** (4): buildAgentMessageItemReference, assistantMessages, referenceIndex, reference


## Detailed Component Walkthrough

### `buildAgentMessageItemReference`
**Type**: Function/Component
**Parameters**: `
  conversation: { message: IMessage[]; reference: IReference[] },
  message: IMessage,
`


## Dependencies and Relationships

**External Dependencies** (4): @/constants/chat, @/interfaces/database/chat, @/pages/chat/interface, lodash

**Related Files in `web/src/pages/agent/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_chat.ts`, `chat_test.ts`