# File Documentation: context.ts

## File Metadata
- **Path**: `web/src/pages/agent/context.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,457 bytes (1.42 KB)
- **Lines**: 51
- **Words**: 120
- **Characters**: 1,457
- **Last Modified**: 2025-11-19T02:13:24.581586
- **Extension**: `.ts`

## Original Source

```typescript
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { HandleType, Position } from '@xyflow/react';
import { createContext } from 'react';
import { useAddNode } from './hooks/use-add-node';
import { useCacheChatLog } from './hooks/use-cache-chat-log';
import { useShowFormDrawer, useShowLogSheet } from './hooks/use-show-drawer';

export const AgentFormContext = createContext<RAGFlowNodeType | undefined>(
  undefined,
);

type AgentInstanceContextType = Pick<
  ReturnType<typeof useAddNode>,
  'addCanvasNode'
> &
  Pick<ReturnType<typeof useShowFormDrawer>, 'showFormDrawer'>;

export const AgentInstanceContext = createContext<AgentInstanceContextType>(
  {} as AgentInstanceContextType,
);

type AgentChatContextType = Pick<
  ReturnType<typeof useShowLogSheet>,
  'showLogSheet'
> & { setLastSendLoadingFunc: (loading: boolean, messageId: string) => void };

export const AgentChatContext = createContext<AgentChatContextType>(
  {} as AgentChatContextType,
);

type AgentChatLogContextType = Pick<
  ReturnType<typeof useCacheChatLog>,
  'addEventList' | 'setCurrentMessageId'
>;

export const AgentChatLogContext = createContext<AgentChatLogContextType>(
  {} as AgentChatLogContextType,
);

export type HandleContextType = {
  nodeId?: string;
  id?: string;
  type: HandleType;
  position: Position;
  isFromConnectionDrag: boolean;
};

export const HandleContext = createContext<HandleContextType>(
  {} as HandleContextType,
);

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/context.ts`.

## Structure Analysis

**Exports** (6): AgentFormContext, AgentInstanceContext, AgentChatContext, AgentChatLogContext, type, HandleContext
**Imports** (6): @/interfaces/database/flow, @xyflow/react, react, ./hooks/use-add-node, ./hooks/use-cache-chat-log, ./hooks/use-show-drawer

## Detailed Component Breakdown

### Component/Function: `AgentFormContext`

### Component/Function: `AgentInstanceContext`

### Component/Function: `AgentChatContext`

### Component/Function: `AgentChatLogContext`

### Component/Function: `HandleContext`


## Dependencies & Imports

- `./hooks/use-add-node`
- `./hooks/use-cache-chat-log`
- `./hooks/use-show-drawer`
- `@/interfaces/database/flow`
- `@xyflow/react`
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

- Potential test files: `web/src/pages/agent/context.ts`, `web/src/pages/agent/context.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [context.ts_kw.md](./context.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.825388*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
