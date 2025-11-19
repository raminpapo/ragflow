# File Documentation: hooks.tsx

## File Metadata
- **Path**: `web/src/pages/profile-setting/sidebar/hooks.tsx`
- **Type**: TypeScript React Component
- **Size**: 626 bytes (0.61 KB)
- **Lines**: 25
- **Words**: 55
- **Characters**: 626
- **Last Modified**: 2025-11-19T02:13:24.805588
- **Extension**: `.tsx`

## Original Source

```tsx
import { useLogout } from '@/hooks/login-hooks';
import { Routes } from '@/routes';
import { useCallback, useState } from 'react';
import { useNavigate } from 'umi';

export const useHandleMenuClick = () => {
  const navigate = useNavigate();
  const [active, setActive] = useState<Routes>();
  const { logout } = useLogout();

  const handleMenuClick = useCallback(
    (key: Routes) => () => {
      if (key === Routes.Logout) {
        logout();
      } else {
        setActive(key);
        navigate(`${Routes.ProfileSetting}${key}`);
      }
    },
    [logout, navigate],
  );

  return { handleMenuClick, active };
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/profile-setting/sidebar/hooks.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useHandleMenuClick
**Imports** (4): @/hooks/login-hooks, @/routes, react, umi

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/login-hooks`
- `@/routes`
- `react`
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

- Potential test files: `web/src/pages/profile-setting/sidebar/hooks.tsx`, `web/src/pages/profile-setting/sidebar/hooks.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [hooks.tsx_kw.md](./hooks.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.026478*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
