# Documentation: hooks.tsx

**Path**: `web/src/pages/profile-setting/hooks.tsx`  
**Lines**: 21  
**Size**: 757 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (2 total):
```typescript
import { ProfileSettingRouteKey } from '@/constants/setting';
import { useSecondPathName } from '@/hooks/route-hook';
```

**Functions/Constants** (3): useGetPageTitle, pathName, LabelMap


## Detailed Component Walkthrough

### `useGetPageTitle`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/constants/setting, @/hooks/route-hook

**Related Files in `web/src/pages/profile-setting/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_hooks.tsx`, `hooks_test.tsx`