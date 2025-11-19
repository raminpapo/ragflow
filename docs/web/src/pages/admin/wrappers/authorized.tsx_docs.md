# File Documentation: authorized.tsx

## File Metadata
- **Path**: `web/src/pages/admin/wrappers/authorized.tsx`
- **Type**: TypeScript React Component
- **Size**: 312 bytes (0.30 KB)
- **Lines**: 10
- **Words**: 30
- **Characters**: 312
- **Last Modified**: 2025-11-19T02:13:24.560585
- **Extension**: `.tsx`

## Original Source

```tsx
import { Routes } from '@/routes';
import authorizationUtil from '@/utils/authorization-util';
import { Navigate, Outlet } from 'umi';

export default function AuthorizedAdminWrapper() {
  const isLogin = !!authorizationUtil.getAuthorization();

  return isLogin ? <Outlet /> : <Navigate to={Routes.Admin} />;
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/admin/wrappers/authorized.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): AuthorizedAdminWrapper
**Imports** (3): @/routes, @/utils/authorization-util, umi

## Detailed Component Breakdown

### Component/Function: `AuthorizedAdminWrapper`


## Dependencies & Imports

- `@/routes`
- `@/utils/authorization-util`
- `umi`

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

- Potential test files: `web/src/pages/admin/wrappers/authorized.tsx`, `web/src/pages/admin/wrappers/authorized.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [authorized.tsx_kw.md](./authorized.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.610153*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
