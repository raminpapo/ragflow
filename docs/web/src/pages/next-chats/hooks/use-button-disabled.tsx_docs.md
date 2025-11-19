# Documentation: use-button-disabled.tsx

**Path**: `web/src/pages/next-chats/hooks/use-button-disabled.tsx`  
**Lines**: 15  
**Size**: 421 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { useGetChatSearchParams } from '@/hooks/use-chat-request';
import { trim } from 'lodash';
import { useParams } from 'umi';

export const useGetSendButtonDisabled = () => {
  const { conversationId } = useGetChatSearchParams();
  const { id: dialogId } = useParams();

  return dialogId === '' || conversationId === '';
};

export const useSendButtonDisabled = (value: string) => {
  return trim(value) === '';
};

```

## Overview

**Imports** (3 total):
```typescript
import { useGetChatSearchParams } from '@/hooks/use-chat-request';
import { trim } from 'lodash';
import { useParams } from 'umi';
```

**Functions/Constants** (2): useGetSendButtonDisabled, useSendButtonDisabled


## Detailed Component Walkthrough

### `useGetSendButtonDisabled`
**Type**: Function/Component

### `useSendButtonDisabled`
**Type**: Function/Component
**Parameters**: `value: string`


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/use-chat-request, lodash, umi

**Related Files in `web/src/pages/next-chats/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-button-disabled.tsx`, `use-button-disabled_test.tsx`