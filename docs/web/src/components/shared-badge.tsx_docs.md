# Documentation: shared-badge.tsx

**Path**: `web/src/components/shared-badge.tsx`  
**Lines**: 13  
**Size**: 397 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useFetchUserInfo } from '@/hooks/user-setting-hooks';
import { PropsWithChildren } from 'react';

export function SharedBadge({ children }: PropsWithChildren) {
  const { data: userInfo } = useFetchUserInfo();

  if (typeof children === 'string' && userInfo.nickname === children) {
    return null;
  }

  return <span className="bg-bg-card rounded-sm px-1 text-xs">{children}</span>;
}

```

## Overview

**Imports** (2 total):
```typescript
import { useFetchUserInfo } from '@/hooks/user-setting-hooks';
import { PropsWithChildren } from 'react';
```

**Functions/Constants** (1): SharedBadge


## Detailed Component Walkthrough

### `SharedBadge`
**Type**: Function/Component
**Parameters**: `{ children }: PropsWithChildren`


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/user-setting-hooks, react

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_shared-badge.tsx`, `shared-badge_test.tsx`