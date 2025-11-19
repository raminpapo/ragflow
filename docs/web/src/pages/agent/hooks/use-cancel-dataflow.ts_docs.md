# Documentation: use-cancel-dataflow.ts

**Path**: `web/src/pages/agent/hooks/use-cancel-dataflow.ts`  
**Lines**: 22  
**Size**: 515 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useCancelDataflow } from '@/hooks/use-agent-request';
import { useCallback } from 'react';

export function useCancelCurrentDataflow({
  messageId,
  stopFetchTrace,
}: {
  messageId: string;
  stopFetchTrace(): void;
}) {
  const { cancelDataflow } = useCancelDataflow();

  const handleCancel = useCallback(async () => {
    const code = await cancelDataflow(messageId);
    if (code === 0) {
      stopFetchTrace();
    }
  }, [cancelDataflow, messageId, stopFetchTrace]);

  return { handleCancel };
}

```

## Overview

**Imports** (2 total):
```typescript
import { useCancelDataflow } from '@/hooks/use-agent-request';
import { useCallback } from 'react';
```

**Functions/Constants** (3): useCancelCurrentDataflow, handleCancel, code


## Detailed Component Walkthrough

### `useCancelCurrentDataflow`
**Type**: Function/Component
**Parameters**: `{
  messageId,
  stopFetchTrace,
}: {
  messageId: string;
  stopFetchTrace(`


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/use-agent-request, react

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-cancel-dataflow.ts`, `use-cancel-dataflow_test.ts`