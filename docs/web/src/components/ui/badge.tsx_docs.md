# File Documentation: badge.tsx

## File Metadata
- **Path**: `web/src/components/ui/badge.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,153 bytes (1.13 KB)
- **Lines**: 39
- **Words**: 128
- **Characters**: 1,153
- **Last Modified**: 2025-11-19T02:13:24.467584
- **Extension**: `.tsx`

## Original Source

```tsx
import { cva, type VariantProps } from 'class-variance-authority';
import * as React from 'react';

import { cn } from '@/lib/utils';

const badgeVariants = cva(
  'inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold transition-colors outline-none focus:outline-none',
  {
    variants: {
      variant: {
        default:
          'border-transparent bg-bg-primary text-text-primary hover:bg-primary/80',
        secondary:
          'border-transparent bg-bg-card text-text-secondary rounded-md',
        success:
          'border-transparent bg-state-success/5 text-state-success rounded-md',
        destructive:
          'border-transparent bg-state-error/5 text-state-error rounded-md',
        outline: 'text-foreground',
      },
    },
    defaultVariants: {
      variant: 'default',
    },
  },
);

export interface BadgeProps
  extends React.HTMLAttributes<HTMLDivElement>,
    VariantProps<typeof badgeVariants> {}

function Badge({ className, variant, ...props }: BadgeProps) {
  return (
    <div className={cn(badgeVariants({ variant }), className)} {...props} />
  );
}

export { Badge, badgeVariants };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/badge.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): interface
**Imports** (3): class-variance-authority, react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `Badge`


## Dependencies & Imports

- `@/lib/utils`
- `class-variance-authority`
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

- Potential test files: `web/src/components/ui/badge.tsx`, `web/src/components/ui/badge.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [badge.tsx_kw.md](./badge.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.564578*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
