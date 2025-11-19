# Documentation: use-is-mcp.ts

**Path**: `web/src/pages/agent/hooks/use-is-mcp.ts`  
**Lines**: 12  
**Size**: 320 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { Operator } from '../constant';
import useGraphStore from '../store';

export function useIsMcp(operatorName: Operator) {
  const clickedToolId = useGraphStore((state) => state.clickedToolId);

  return (
    operatorName === Operator.Tool &&
    Object.values(Operator).every((x) => x !== clickedToolId)
  );
}

```

## Overview

**Imports** (2 total):
```typescript
import { Operator } from '../constant';
import useGraphStore from '../store';
```

**Functions/Constants** (2): useIsMcp, clickedToolId


## Detailed Component Walkthrough

### `useIsMcp`
**Type**: Function/Component
**Parameters**: `operatorName: Operator`


## Dependencies and Relationships

**Relative Imports** (2): ../constant, ../store

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-is-mcp.ts`, `use-is-mcp_test.ts`