# Documentation: badge.tsx

**Path**: `web/src/components/ui/badge.tsx`  
**Lines**: 39  
**Size**: 1153 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (3 total):
```typescript
import { cva, type VariantProps } from 'class-variance-authority';
import * as React from 'react';
import { cn } from '@/lib/utils';
```

**Interfaces** (1): BadgeProps

**Type Definitions** (1): VariantProps

**Functions/Constants** (2): badgeVariants, Badge


## Detailed Component Walkthrough

### `Badge`
**Type**: Function/Component
**Parameters**: `{ className, variant, ...props }: BadgeProps`


## Dependencies and Relationships

**External Dependencies** (3): class-variance-authority, react, @/lib/utils

**Related Files in `web/src/components/ui/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_badge.tsx`, `badge_test.tsx`