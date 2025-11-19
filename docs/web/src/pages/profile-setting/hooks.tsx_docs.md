# File Documentation: hooks.tsx

## File Metadata
- **Path**: `web/src/pages/profile-setting/hooks.tsx`
- **Type**: TypeScript React Component
- **Size**: 757 bytes (0.74 KB)
- **Lines**: 21
- **Words**: 58
- **Characters**: 757
- **Last Modified**: 2025-11-19T02:13:24.797588
- **Extension**: `.tsx`

## Original Source

```tsx
import { ProfileSettingRouteKey } from '@/constants/setting';
import { useSecondPathName } from '@/hooks/route-hook';

export const useGetPageTitle = (): string => {
  const pathName = useSecondPathName();

  const LabelMap = {
    [ProfileSettingRouteKey.Profile]: 'User profile',
    [ProfileSettingRouteKey.Plan]: 'Plan & balance',
    [ProfileSettingRouteKey.Model]: 'Model management',
    [ProfileSettingRouteKey.System]: 'System',
    [ProfileSettingRouteKey.Api]: 'Api',
    [ProfileSettingRouteKey.Team]: 'Team management',
    [ProfileSettingRouteKey.Prompt]: 'Prompt management',
    [ProfileSettingRouteKey.Chunk]: 'Chunking method',
    [ProfileSettingRouteKey.Logout]: 'Logout',
  };

  return LabelMap[pathName as ProfileSettingRouteKey];
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/profile-setting/hooks.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useGetPageTitle
**Imports** (2): @/constants/setting, @/hooks/route-hook

## Detailed Component Breakdown

### Component/Function: `LabelMap`


## Dependencies & Imports

- `@/constants/setting`
- `@/hooks/route-hook`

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

- Potential test files: `web/src/pages/profile-setting/hooks.tsx`, `web/src/pages/profile-setting/hooks.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [hooks.tsx_kw.md](./hooks.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.955404*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
