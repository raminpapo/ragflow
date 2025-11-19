# Documentation: system-hooks.ts

**Path**: `web/src/hooks/system-hooks.ts`  
**Lines**: 19  
**Size**: 588 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import userService from '@/services/user-service';
import { useQuery } from '@tanstack/react-query';

/**
 * Hook to fetch system configuration including register enable status
 * @returns System configuration with loading status
 */
export const useSystemConfig = () => {
  const { data, isLoading } = useQuery({
    queryKey: ['systemConfig'],
    queryFn: async () => {
      const { data = {} } = await userService.getSystemConfig();
      return data.data || { registerEnabled: 1 }; // Default to enabling registration
    },
  });

  return { config: data, loading: isLoading };
};

```

## Overview

**Imports** (2 total):
```typescript
import userService from '@/services/user-service';
import { useQuery } from '@tanstack/react-query';
```

**Functions/Constants** (1): useSystemConfig


## Detailed Component Walkthrough

### `useSystemConfig`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/services/user-service, @tanstack/react-query

**Related Files in `web/src/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_system-hooks.ts`, `system-hooks_test.ts`