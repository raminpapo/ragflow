# Documentation: chat.ts

**Path**: `web/src/utils/chat.ts`  
**Lines**: 87  
**Size**: 2382 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import {
  ChatVariableEnabledField,
  EmptyConversationId,
} from '@/constants/chat';
import { Message } from '@/interfaces/database/chat';
import { IMessage } from '@/pages/chat/interface';
import { omit } from 'lodash';
import { v4 as uuid } from 'uuid';

export const isConversationIdExist = (conversationId: string) => {
  return conversationId !== EmptyConversationId && conversationId !== '';
};

export const buildMessageUuid = (message: Partial<Message | IMessage>) => {
  if ('id' in message && message.id) {
    return message.id;
  }
  return uuid();
};

export const buildMessageListWithUuid = (messages?: Message[]) => {
  return (
    messages?.map((x: Message | IMessage) => ({
      ...omit(x, 'reference'),
      id: buildMessageUuid(x),
    })) ?? []
  );
};

export const getConversationId = () => {
  return uuid().replace(/-/g, '');
};

// When rendering each message, add a prefix to the id to ensure uniqueness.
export const buildMessageUuidWithRole = (
  message: Partial<Message | IMessage>,
) => {
  return `${message.role}_${message.id}`;
};

// Preprocess LaTeX equations to be rendered by KaTeX
// ref: https://github.com/remarkjs/react-markdown/issues/785

export const preprocessLaTeX = (content: string) => {
  const blockProcessedContent = content.replace(
    /\\\[([\s\S]*?)\\\]/g,
    (_, equation) => `$$${equation}$$`,
  );
  const inlineProcessedContent = blockProcessedContent.replace(
    /\\\(([\s\S]*?)\\\)/g,
    (_, equation) => `$${equation}$`,
  );
  return inlineProcessedContent;
};

export function replaceThinkToSection(text: string = '') {
  const pattern = /<think>([\s\S]*?)<\/think>/g;

  const result = text.replace(pattern, '<section class="think">$1</section>');

  return result;
}

export function setInitialChatVariableEnabledFieldValue(
  field: ChatVariableEnabledField,
) {
  return false;
  return field !== ChatVariableEnabledField.MaxTokensEnabled;
}

const ShowImageFields = ['image', 'table'];

export function showImage(filed?: string) {
  return ShowImageFields.some((x) => x === filed);
}

export function setChatVariableEnabledFieldValuePage() {
  const variableCheckBoxFieldMap = Object.values(
    ChatVariableEnabledField,
  ).reduce<Record<string, boolean>>((pre, cur) => {
    pre[cur] = cur !== ChatVariableEnabledField.MaxTokensEnabled;
    return pre;
  }, {});

  return variableCheckBoxFieldMap;
}

```

## Overview

**Imports** (5 total):
```typescript
import {
import { Message } from '@/interfaces/database/chat';
import { IMessage } from '@/pages/chat/interface';
import { omit } from 'lodash';
import { v4 as uuid } from 'uuid';
```

**Functions/Constants** (16): isConversationIdExist, buildMessageUuid, buildMessageListWithUuid, getConversationId, buildMessageUuidWithRole, preprocessLaTeX, blockProcessedContent, inlineProcessedContent, replaceThinkToSection, pattern, result, setInitialChatVariableEnabledFieldValue, ShowImageFields, showImage, setChatVariableEnabledFieldValuePage, variableCheckBoxFieldMap


## Detailed Component Walkthrough

### `isConversationIdExist`
**Type**: Function/Component
**Parameters**: `conversationId: string`

### `buildMessageUuid`
**Type**: Function/Component
**Parameters**: `message: Partial<Message | IMessage>`

### `buildMessageListWithUuid`
**Type**: Function/Component
**Parameters**: `messages?: Message[]`

### `getConversationId`
**Type**: Function/Component

### `buildMessageUuidWithRole`
**Type**: Function/Component
**Parameters**: `
  message: Partial<Message | IMessage>,
`

### `preprocessLaTeX`
**Type**: Function/Component
**Parameters**: `content: string`

### `replaceThinkToSection`
**Type**: Function/Component
**Parameters**: `text: string = ''`

### `setInitialChatVariableEnabledFieldValue`
**Type**: Function/Component
**Parameters**: `
  field: ChatVariableEnabledField,
`

### `showImage`
**Type**: Function/Component
**Parameters**: `filed?: string`

### `setChatVariableEnabledFieldValuePage`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/interfaces/database/chat, @/pages/chat/interface, lodash, uuid

**Related Files in `web/src/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_chat.ts`, `chat_test.ts`