# File Documentation: utils.ts

## File Metadata
- **Path**: `web/src/pages/chat/utils.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,643 bytes (1.60 KB)
- **Lines**: 54
- **Words**: 155
- **Characters**: 1,643
- **Last Modified**: 2025-11-19T02:13:24.693587
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/chat/utils.ts`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (5): isConversationIdExist, getDocumentIdsFromConversionReference, buildMessageItemReference, currentReg, replaceTextByOldReg
**Imports** (5): @/constants/chat, @/interfaces/database/chat, lodash, ./constants, ./interface

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./constants`
- `./interface`
- `@/constants/chat`
- `@/interfaces/database/chat`
- `lodash`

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

- Potential test files: `web/src/pages/chat/utils.ts`, `web/src/pages/chat/utils.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [utils.ts_kw.md](./utils.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.928949*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
