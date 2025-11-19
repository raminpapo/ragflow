# Documentation: use-find-mcp-by-id.ts

**Path**: `web/src/pages/agent/hooks/use-find-mcp-by-id.ts`  
**Lines**: 13  
**Size**: 263 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useListMcpServer } from '@/hooks/use-mcp-request';

export function useFindMcpById() {
  const { data } = useListMcpServer();

  const findMcpById = (id: string) =>
    data.mcp_servers.find((item) => item.id === id);

  return {
    findMcpById,
  };
}

```

## Overview

**Imports** (1 total):
```typescript
import { useListMcpServer } from '@/hooks/use-mcp-request';
```

**Functions/Constants** (2): useFindMcpById, findMcpById


## Detailed Component Walkthrough

### `useFindMcpById`
**Type**: Function/Component

### `findMcpById`
**Type**: Function/Component
**Parameters**: `id: string`


## Dependencies and Relationships

**External Dependencies** (1): @/hooks/use-mcp-request

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-find-mcp-by-id.ts`, `use-find-mcp-by-id_test.ts`