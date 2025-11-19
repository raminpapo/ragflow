# File Documentation: use-button-disabled.tsx

## File Metadata
- **Path**: `web/src/pages/next-chats/hooks/use-button-disabled.tsx`
- **Type**: TypeScript React Component
- **Size**: 421 bytes (0.41 KB)
- **Lines**: 15
- **Words**: 36
- **Characters**: 421
- **Last Modified**: 2025-11-19T02:13:24.785588
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/next-chats/hooks/use-button-disabled.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): useGetSendButtonDisabled, useSendButtonDisabled
**Imports** (3): @/hooks/use-chat-request, lodash, umi

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/use-chat-request`
- `lodash`
- `umi`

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

- Potential test files: `web/src/pages/next-chats/hooks/use-button-disabled.tsx`, `web/src/pages/next-chats/hooks/use-button-disabled.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [use-button-disabled.tsx_kw.md](./use-button-disabled.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.817908*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
