# File Documentation: use-set-chat-route.ts

## File Metadata
- **Path**: `web/src/pages/next-chats/hooks/use-set-chat-route.ts`
- **Type**: TypeScript Source Code
- **Size**: 840 bytes (0.82 KB)
- **Lines**: 26
- **Words**: 56
- **Characters**: 840
- **Last Modified**: 2025-11-19T02:13:24.787588
- **Extension**: `.ts`

## Original Source

```typescript
import { ChatSearchParams } from '@/constants/chat';
import { useCallback, useMemo } from 'react';
import { useSearchParams } from 'umi';

export const useSetChatRouteParams = () => {
  const [currentQueryParameters, setSearchParams] = useSearchParams();
  const newQueryParameters: URLSearchParams = useMemo(
    () => new URLSearchParams(currentQueryParameters.toString()),
    [currentQueryParameters],
  );

  const setConversationIsNew = useCallback(
    (value: string) => {
      newQueryParameters.set(ChatSearchParams.isNew, value);
      setSearchParams(newQueryParameters);
    },
    [newQueryParameters, setSearchParams],
  );

  const getConversationIsNew = useCallback(() => {
    return newQueryParameters.get(ChatSearchParams.isNew);
  }, [newQueryParameters]);

  return { setConversationIsNew, getConversationIsNew };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/next-chats/hooks/use-set-chat-route.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useSetChatRouteParams
**Imports** (3): @/constants/chat, react, umi

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/constants/chat`
- `react`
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

- Potential test files: `web/src/pages/next-chats/hooks/use-set-chat-route.ts`, `web/src/pages/next-chats/hooks/use-set-chat-route.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [use-set-chat-route.ts_kw.md](./use-set-chat-route.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.848064*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
