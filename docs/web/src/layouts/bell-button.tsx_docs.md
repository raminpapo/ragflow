# File Documentation: bell-button.tsx

## File Metadata
- **Path**: `web/src/layouts/bell-button.tsx`
- **Type**: TypeScript React Component
- **Size**: 931 bytes (0.91 KB)
- **Lines**: 29
- **Words**: 97
- **Characters**: 931
- **Last Modified**: 2025-11-19T02:13:24.499585
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/layouts/bell-button.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): BellButton
**Imports** (6): @/components/ui/button, @/hooks/route-hook, @/hooks/use-user-setting-request, @/pages/user-setting/constants, lucide-react, react

## Detailed Component Breakdown

### Component/Function: `BellButton`


## Dependencies & Imports

- `@/components/ui/button`
- `@/hooks/route-hook`
- `@/hooks/use-user-setting-request`
- `@/pages/user-setting/constants`
- `lucide-react`
- `react`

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

- Potential test files: `web/src/layouts/bell-button.tsx`, `web/src/layouts/bell-button.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [bell-button.tsx_kw.md](./bell-button.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.015820*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
