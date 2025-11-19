# Documentation: use-chat-logic.ts

**Path**: `web/src/pages/agent/hooks/use-chat-logic.ts`  
**Lines**: 61  
**Size**: 1742 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (7 total):
```typescript
import { MessageType } from '@/constants/chat';
import { Message } from '@/interfaces/database/chat';
import { IMessage } from '@/pages/chat/interface';
import { get } from 'lodash';
import { useCallback, useMemo } from 'react';
import { BeginQuery } from '../interface';
import { buildBeginQueryWithObject } from '../utils';
```

**Type Definitions** (1): IAwaitCompentData

**Functions/Constants** (9): useAwaitCompentData, getInputs, buildInputList, handleOk, inputs, nextInputs, isWaitting, temp, flag


## Detailed Component Walkthrough

### `useAwaitCompentData`
**Type**: Function/Component
**Parameters**: `props: IAwaitCompentData`


## Dependencies and Relationships

**External Dependencies** (5): @/constants/chat, @/interfaces/database/chat, @/pages/chat/interface, lodash, react
**Relative Imports** (2): ../interface, ../utils

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-chat-logic.ts`, `use-chat-logic_test.ts`