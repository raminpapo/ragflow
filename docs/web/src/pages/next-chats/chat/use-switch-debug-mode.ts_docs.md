# Documentation: use-switch-debug-mode.ts

**Path**: `web/src/pages/next-chats/chat/use-switch-debug-mode.ts`  
**Lines**: 15  
**Size**: 303 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useCallback, useState } from 'react';

export function useSwitchDebugMode() {
  const [isDebugMode, setIsDebugMode] = useState(false);

  const switchDebugMode = useCallback(() => {
    setIsDebugMode(!isDebugMode);
  }, [isDebugMode]);

  return {
    isDebugMode,
    switchDebugMode,
  };
}

```

## Overview

**Imports** (1 total):
```typescript
import { useCallback, useState } from 'react';
```

**Functions/Constants** (2): useSwitchDebugMode, switchDebugMode


## Detailed Component Walkthrough

### `useSwitchDebugMode`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): react

**Related Files in `web/src/pages/next-chats/chat/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-switch-debug-mode.ts`, `use-switch-debug-mode_test.ts`