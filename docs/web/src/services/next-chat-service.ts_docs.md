# File Documentation: next-chat-service.ts

## File Metadata
- **Path**: `web/src/services/next-chat-service.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,563 bytes (2.50 KB)
- **Lines**: 144
- **Words**: 184
- **Characters**: 2,563
- **Last Modified**: 2025-11-19T02:13:24.840589
- **Extension**: `.ts`

## Original Source

```typescript
import api from '@/utils/api';
import { registerNextServer } from '@/utils/register-server';

const {
  getDialog,
  setDialog,
  // listDialog,
  removeDialog,
  getConversation,
  getConversationSSE,
  setConversation,
  completeConversation,
  listConversation,
  removeConversation,
  createToken,
  listToken,
  removeToken,
  getStats,
  createExternalConversation,
  getExternalConversation,
  completeExternalConversation,
  uploadAndParseExternal,
  deleteMessage,
  thumbup,
  tts,
  ask,
  mindmap,
  getRelatedQuestions,
  listNextDialog,
  upload_and_parse,
  fetchExternalChatInfo,
} = api;

const methods = {
  getDialog: {
    url: getDialog,
    method: 'get',
  },
  setDialog: {
    url: setDialog,
    method: 'post',
  },
  removeDialog: {
    url: removeDialog,
    method: 'post',
  },
  listDialog: {
    url: listNextDialog,
    method: 'post',
  },
  listConversation: {
    url: listConversation,
    method: 'get',
  },
  getConversation: {
    url: getConversation,
    method: 'get',
  },
  getConversationSSE: {
    url: getConversationSSE,
    method: 'get',
  },
  setConversation: {
    url: setConversation,
    method: 'post',
  },
  completeConversation: {
    url: completeConversation,
    method: 'post',
  },
  removeConversation: {
    url: removeConversation,
    method: 'post',
  },
  createToken: {
    url: createToken,
    method: 'post',
  },
  listToken: {
    url: listToken,
    method: 'get',
  },
  removeToken: {
    url: removeToken,
    method: 'post',
  },
  getStats: {
    url: getStats,
    method: 'get',
  },
  createExternalConversation: {
    url: createExternalConversation,
    method: 'get',
  },
  getExternalConversation: {
    url: getExternalConversation,
    method: 'get',
  },
  completeExternalConversation: {
    url: completeExternalConversation,
    method: 'post',
  },
  uploadAndParseExternal: {
    url: uploadAndParseExternal,
    method: 'post',
  },
  deleteMessage: {
    url: deleteMessage,
    method: 'post',
  },
  thumbup: {
    url: thumbup,
    method: 'post',
  },
  tts: {
    url: tts,
    method: 'post',
  },
  ask: {
    url: ask,
    method: 'post',
  },
  getMindMap: {
    url: mindmap,
    method: 'post',
  },
  getRelatedQuestions: {
    url: getRelatedQuestions,
    method: 'post',
  },
  uploadAndParse: {
    method: 'post',
    url: upload_and_parse,
  },
  fetchExternalChatInfo: {
    url: fetchExternalChatInfo,
    method: 'get',
  },
} as const;

const chatService = registerNextServer<keyof typeof methods>(methods);

export default chatService;

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/services/next-chat-service.ts`.

## Structure Analysis

**Exports** (1): chatService
**Imports** (2): @/utils/api, @/utils/register-server

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/utils/api`
- `@/utils/register-server`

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

- Potential test files: `web/src/services/next-chat-service.ts`, `web/src/services/next-chat-service.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [next-chat-service.ts_kw.md](./next-chat-service.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.341032*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
