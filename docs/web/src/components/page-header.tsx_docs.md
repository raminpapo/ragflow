# Documentation: page-header.tsx

**Path**: `web/src/components/page-header.tsx`  
**Lines**: 10  
**Size**: 239 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { PropsWithChildren } from 'react';

export function PageHeader({ children }: PropsWithChildren) {
  return (
    <header className="flex justify-between items-center bg-text-title-invert p-5">
      {children}
    </header>
  );
}

```

## Overview

**Imports** (1 total):
```typescript
import { PropsWithChildren } from 'react';
```

**Functions/Constants** (1): PageHeader


## Detailed Component Walkthrough

### `PageHeader`
**Type**: Function/Component
**Parameters**: `{ children }: PropsWithChildren`


## Dependencies and Relationships

**External Dependencies** (1): react

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_page-header.tsx`, `page-header_test.tsx`