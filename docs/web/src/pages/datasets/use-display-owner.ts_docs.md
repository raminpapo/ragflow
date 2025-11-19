# Documentation: use-display-owner.ts

**Path**: `web/src/pages/datasets/use-display-owner.ts`  
**Lines**: 18  
**Size**: 419 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useFetchTenantInfo } from '@/hooks/user-setting-hooks';
import { useCallback } from 'react';

export function useDisplayOwnerName() {
  const { data } = useFetchTenantInfo();
  const getOwnerName = useCallback(
    (tenantId: string, nickname: string) => {
      if (tenantId === data.tenant_id) {
        return null;
      }
      return nickname;
    },
    [data.tenant_id],
  );

  return getOwnerName;
}

```

## Overview

**Imports** (2 total):
```typescript
import { useFetchTenantInfo } from '@/hooks/user-setting-hooks';
import { useCallback } from 'react';
```

**Functions/Constants** (2): useDisplayOwnerName, getOwnerName


## Detailed Component Walkthrough

### `useDisplayOwnerName`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/user-setting-hooks, react

**Related Files in `web/src/pages/datasets/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-display-owner.ts`, `use-display-owner_test.ts`