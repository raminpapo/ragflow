# Documentation: next.tsx

**Path**: `web/src/layouts/next.tsx`  
**Lines**: 12  
**Size**: 218 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Outlet } from 'umi';
import { Header } from './next-header';

export default function NextLayout() {
  return (
    <main className="h-full flex flex-col">
      <Header />
      <Outlet />
    </main>
  );
}

```

## Overview

**Imports** (2 total):
```typescript
import { Outlet } from 'umi';
import { Header } from './next-header';
```

**Functions/Constants** (1): NextLayout


## Detailed Component Walkthrough

### `NextLayout`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): umi
**Relative Imports** (1): ./next-header

**Related Files in `web/src/layouts/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_next.tsx`, `next_test.tsx`