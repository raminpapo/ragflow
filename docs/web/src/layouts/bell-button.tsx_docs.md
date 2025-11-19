# Documentation: bell-button.tsx

**Path**: `web/src/layouts/bell-button.tsx`  
**Lines**: 29  
**Size**: 931 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Button } from '@/components/ui/button';
import { useNavigateWithFromState } from '@/hooks/route-hook';
import { useListTenant } from '@/hooks/use-user-setting-request';
import { TenantRole } from '@/pages/user-setting/constants';
import { BellRing } from 'lucide-react';
import { useCallback, useMemo } from 'react';

export function BellButton() {
  const { data } = useListTenant();
  const navigate = useNavigateWithFromState();

  const showBell = useMemo(() => {
    return data.some((x) => x.role === TenantRole.Invite);
  }, [data]);

  const handleBellClick = useCallback(() => {
    navigate('/user-setting/team');
  }, [navigate]);

  return showBell ? (
    <Button variant={'ghost'} onClick={handleBellClick}>
      <div className="relative">
        <BellRing className="size-4 " />
        <span className="absolute size-1 rounded -right-1 -top-1 bg-red-600"></span>
      </div>
    </Button>
  ) : null;
}

```

## Overview

**Imports** (6 total):
```typescript
import { Button } from '@/components/ui/button';
import { useNavigateWithFromState } from '@/hooks/route-hook';
import { useListTenant } from '@/hooks/use-user-setting-request';
import { TenantRole } from '@/pages/user-setting/constants';
import { BellRing } from 'lucide-react';
import { useCallback, useMemo } from 'react';
```

**Functions/Constants** (4): BellButton, navigate, showBell, handleBellClick


## Detailed Component Walkthrough

### `BellButton`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (6): @/components/ui/button, @/hooks/route-hook, @/hooks/use-user-setting-request, @/pages/user-setting/constants, lucide-react, react

**Related Files in `web/src/layouts/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_bell-button.tsx`, `bell-button_test.tsx`