# Documentation: authorized.tsx

**Path**: `web/src/pages/admin/wrappers/authorized.tsx`  
**Lines**: 10  
**Size**: 312 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Routes } from '@/routes';
import authorizationUtil from '@/utils/authorization-util';
import { Navigate, Outlet } from 'umi';

export default function AuthorizedAdminWrapper() {
  const isLogin = !!authorizationUtil.getAuthorization();

  return isLogin ? <Outlet /> : <Navigate to={Routes.Admin} />;
}

```

## Overview

**Imports** (3 total):
```typescript
import { Routes } from '@/routes';
import authorizationUtil from '@/utils/authorization-util';
import { Navigate, Outlet } from 'umi';
```

**Functions/Constants** (2): AuthorizedAdminWrapper, isLogin


## Detailed Component Walkthrough

### `AuthorizedAdminWrapper`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/routes, @/utils/authorization-util, umi

**Related Files in `web/src/pages/admin/wrappers/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_authorized.tsx`, `authorized_test.tsx`