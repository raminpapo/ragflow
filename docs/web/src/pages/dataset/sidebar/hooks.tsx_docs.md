# Documentation: hooks.tsx

**Path**: `web/src/pages/dataset/sidebar/hooks.tsx`  
**Lines**: 18  
**Size**: 413 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { Routes } from '@/routes';
import { useCallback } from 'react';
import { useNavigate, useParams } from 'umi';

export const useHandleMenuClick = () => {
  const navigate = useNavigate();
  const { id } = useParams();

  const handleMenuClick = useCallback(
    (key: Routes) => () => {
      navigate(`${Routes.DatasetBase}${key}/${id}`);
    },
    [id, navigate],
  );

  return { handleMenuClick };
};

```

## Overview

**Imports** (3 total):
```typescript
import { Routes } from '@/routes';
import { useCallback } from 'react';
import { useNavigate, useParams } from 'umi';
```

**Functions/Constants** (3): useHandleMenuClick, navigate, handleMenuClick


## Detailed Component Walkthrough

### `useHandleMenuClick`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/routes, react, umi

**Related Files in `web/src/pages/dataset/sidebar/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_hooks.tsx`, `hooks_test.tsx`