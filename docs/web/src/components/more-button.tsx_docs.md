# File Documentation: more-button.tsx

## File Metadata
- **Path**: `web/src/components/more-button.tsx`
- **Type**: TypeScript React Component
- **Size**: 528 bytes (0.52 KB)
- **Lines**: 21
- **Words**: 53
- **Characters**: 528
- **Last Modified**: 2025-11-19T02:13:24.445584
- **Extension**: `.tsx`

## Original Source

```tsx
import { cn } from '@/lib/utils';
import { Ellipsis } from 'lucide-react';
import React from 'react';
import { Button, ButtonProps } from './ui/button';

export const MoreButton = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, size, ...props }, ref) => {
    return (
      <Button
        ref={ref}
        variant="ghost"
        size={size || 'icon'}
        className={cn('invisible group-hover:visible size-3.5', className)}
        {...props}
      >
        <Ellipsis />
      </Button>
    );
  },
);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/more-button.tsx`.

## Structure Analysis

**Exports** (1): MoreButton
**Imports** (4): @/lib/utils, lucide-react, react, ./ui/button

## Detailed Component Breakdown

### Component/Function: `MoreButton`


## Dependencies & Imports

- `./ui/button`
- `@/lib/utils`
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

- Potential test files: `web/src/components/more-button.tsx`, `web/src/components/more-button.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [more-button.tsx_kw.md](./more-button.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.324397*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
