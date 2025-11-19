# Documentation: hooks.tsx

**Path**: `web/src/pages/profile-setting/sidebar/hooks.tsx`  
**Lines**: 25  
**Size**: 626 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (4 total):
```typescript
import { useLogout } from '@/hooks/login-hooks';
import { Routes } from '@/routes';
import { useCallback, useState } from 'react';
import { useNavigate } from 'umi';
```

**Functions/Constants** (3): useHandleMenuClick, navigate, handleMenuClick


## Detailed Component Walkthrough

### `useHandleMenuClick`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/login-hooks, @/routes, react, umi

**Related Files in `web/src/pages/profile-setting/sidebar/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_hooks.tsx`, `hooks_test.tsx`