# Documentation: utils.ts

**Path**: `web/src/pages/chat/utils.ts`  
**Lines**: 54  
**Size**: 1643 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { MessageType } from '@/constants/chat';
import { IConversation, IReference } from '@/interfaces/database/chat';
import { isEmpty } from 'lodash';
import { EmptyConversationId } from './constants';
import { IMessage } from './interface';

export const isConversationIdExist = (conversationId: string) => {
  return conversationId !== EmptyConversationId && conversationId !== '';
};

export const getDocumentIdsFromConversionReference = (data: IConversation) => {
  const documentIds = data.reference.reduce(
    (pre: Array<string>, cur: IReference) => {
      cur.doc_aggs
        ?.map((x) => x.doc_id)
        .forEach((x) => {
          if (pre.every((y) => y !== x)) {
            pre.push(x);
          }
        });
      return pre;
    },
    [],
  );
  return documentIds.join(',');
};

export const buildMessageItemReference = (
  conversation: { message: IMessage[]; reference: IReference[] },
  message: IMessage,
) => {
  const assistantMessages = conversation.message
    ?.filter((x) => x.role === MessageType.Assistant)
    .slice(1);
  const referenceIndex = assistantMessages.findIndex(
    (x) => x.id === message.id,
  );
  const reference = !isEmpty(message?.reference)
    ? message?.reference
    : (conversation?.reference ?? [])[referenceIndex];

  return reference ?? { doc_aggs: [], chunks: [], total: 0 };
};

const oldReg = /(#{2}\d+\${2})/g;
export const currentReg = /\[ID:(\d+)\]/g;

// To be compatible with the old index matching mode
export const replaceTextByOldReg = (text: string) => {
  return text?.replace(oldReg, (substring: string) => {
    return `[ID:${substring.slice(2, -2)}]`;
  });
};

```

## Overview

**Imports** (5 total):
```typescript
import { MessageType } from '@/constants/chat';
import { IConversation, IReference } from '@/interfaces/database/chat';
import { isEmpty } from 'lodash';
import { EmptyConversationId } from './constants';
import { IMessage } from './interface';
```

**Functions/Constants** (10): isConversationIdExist, getDocumentIdsFromConversionReference, documentIds, buildMessageItemReference, assistantMessages, referenceIndex, reference, oldReg, currentReg, replaceTextByOldReg


## Detailed Component Walkthrough

### `isConversationIdExist`
**Type**: Function/Component
**Parameters**: `conversationId: string`

### `getDocumentIdsFromConversionReference`
**Type**: Function/Component
**Parameters**: `data: IConversation`

### `buildMessageItemReference`
**Type**: Function/Component
**Parameters**: `
  conversation: { message: IMessage[]; reference: IReference[] },
  message: IMessage,
`

### `replaceTextByOldReg`
**Type**: Function/Component
**Parameters**: `text: string`


## Dependencies and Relationships

**External Dependencies** (3): @/constants/chat, @/interfaces/database/chat, lodash
**Relative Imports** (2): ./constants, ./interface

**Related Files in `web/src/pages/chat/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_utils.ts`, `utils_test.ts`