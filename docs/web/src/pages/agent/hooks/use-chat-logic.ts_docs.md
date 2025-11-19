# File Documentation: use-chat-logic.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-chat-logic.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,742 bytes (1.70 KB)
- **Lines**: 61
- **Words**: 146
- **Characters**: 1,742
- **Last Modified**: 2025-11-19T02:13:24.662587
- **Extension**: `.ts`

## Original Source

```typescript
import { MessageType } from '@/constants/chat';
import { Message } from '@/interfaces/database/chat';
import { IMessage } from '@/pages/chat/interface';
import { get } from 'lodash';
import { useCallback, useMemo } from 'react';
import { BeginQuery } from '../interface';
import { buildBeginQueryWithObject } from '../utils';
type IAwaitCompentData = {
  derivedMessages: IMessage[];
  sendFormMessage: (params: {
    inputs: Record<string, BeginQuery>;
    id: string;
  }) => void;
  canvasId: string;
};
const useAwaitCompentData = (props: IAwaitCompentData) => {
  const { derivedMessages, sendFormMessage, canvasId } = props;

  const getInputs = useCallback((message: Message) => {
    return get(message, 'data.inputs', {}) as Record<string, BeginQuery>;
  }, []);

  const buildInputList = useCallback(
    (message: Message) => {
      return Object.entries(getInputs(message)).map(([key, val]) => {
        return {
          ...val,
          key,
        };
      });
    },
    [getInputs],
  );

  const handleOk = useCallback(
    (message: Message) => (values: BeginQuery[]) => {
      const inputs = getInputs(message);
      const nextInputs = buildBeginQueryWithObject(inputs, values);
      sendFormMessage({
        inputs: nextInputs,
        id: canvasId,
      });
    },
    [getInputs, sendFormMessage, canvasId],
  );

  const isWaitting = useMemo(() => {
    const temp = derivedMessages?.some((message, i) => {
      const flag =
        message.role === MessageType.Assistant &&
        derivedMessages.length - 1 === i &&
        message.data;
      return flag;
    });
    return temp;
  }, [derivedMessages]);
  return { getInputs, buildInputList, handleOk, isWaitting };
};

export { useAwaitCompentData };

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-chat-logic.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Imports** (7): @/constants/chat, @/interfaces/database/chat, @/pages/chat/interface, lodash, react, ../interface, ../utils

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../interface`
- `../utils`
- `@/constants/chat`
- `@/interfaces/database/chat`
- `@/pages/chat/interface`
- `lodash`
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

- Potential test files: `web/src/pages/agent/hooks/use-chat-logic.ts`, `web/src/pages/agent/hooks/use-chat-logic.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [use-chat-logic.ts_kw.md](./use-chat-logic.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.542256*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
