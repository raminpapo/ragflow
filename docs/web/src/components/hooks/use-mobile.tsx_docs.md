# Documentation: use-mobile.tsx

**Path**: `web/src/components/hooks/use-mobile.tsx`  
**Lines**: 22  
**Size**: 585 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import * as React from 'react';

const MOBILE_BREAKPOINT = 768;

export function useIsMobile() {
  const [isMobile, setIsMobile] = React.useState<boolean | undefined>(
    undefined,
  );

  React.useEffect(() => {
    const mql = window.matchMedia(`(max-width: ${MOBILE_BREAKPOINT - 1}px)`);
    const onChange = () => {
      setIsMobile(window.innerWidth < MOBILE_BREAKPOINT);
    };
    mql.addEventListener('change', onChange);
    setIsMobile(window.innerWidth < MOBILE_BREAKPOINT);
    return () => mql.removeEventListener('change', onChange);
  }, []);

  return !!isMobile;
}

```

## Overview

**Imports** (1 total):
```typescript
import * as React from 'react';
```

**Functions/Constants** (4): MOBILE_BREAKPOINT, useIsMobile, mql, onChange


## Detailed Component Walkthrough

### `useIsMobile`
**Type**: Function/Component

### `onChange`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): react

**Related Files in `web/src/components/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-mobile.tsx`, `use-mobile_test.tsx`