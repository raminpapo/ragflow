# File Documentation: toggle.tsx

## File Metadata
- **Path**: `web/src/components/ui/toggle.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,579 bytes (1.54 KB)
- **Lines**: 48
- **Words**: 201
- **Characters**: 1,579
- **Last Modified**: 2025-11-19T02:13:24.479585
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import * as TogglePrimitive from '@radix-ui/react-toggle';
import { cva, type VariantProps } from 'class-variance-authority';
import * as React from 'react';

import { cn } from '@/lib/utils';

const toggleVariants = cva(
  "inline-flex items-center justify-center gap-2 rounded-md text-sm font-medium hover:bg-muted hover:text-muted-foreground disabled:pointer-events-none disabled:opacity-50 data-[state=on]:bg-accent data-[state=on]:text-accent-foreground [&_svg]:pointer-events-none [&_svg:not([class*='size-'])]:size-4 [&_svg]:shrink-0 focus-visible:border-ring focus-visible:ring-ring/50 focus-visible:ring-[3px] outline-none transition-[color,box-shadow] aria-invalid:ring-destructive/20 dark:aria-invalid:ring-destructive/40 aria-invalid:border-destructive whitespace-nowrap",
  {
    variants: {
      variant: {
        default: 'bg-transparent',
        outline:
          'border border-input bg-transparent shadow-xs hover:bg-accent hover:text-accent-foreground',
      },
      size: {
        default: 'h-9 px-2 min-w-9',
        sm: 'h-8 px-1.5 min-w-8',
        lg: 'h-10 px-2.5 min-w-10',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  },
);

function Toggle({
  className,
  variant,
  size,
  ...props
}: React.ComponentProps<typeof TogglePrimitive.Root> &
  VariantProps<typeof toggleVariants>) {
  return (
    <TogglePrimitive.Root
      data-slot="toggle"
      className={cn(toggleVariants({ variant, size, className }))}
      {...props}
    />
  );
}

export { Toggle, toggleVariants };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/toggle.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Imports** (4): @radix-ui/react-toggle, class-variance-authority, react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `Toggle`


## Dependencies & Imports

- `@/lib/utils`
- `@radix-ui/react-toggle`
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

- Potential test files: `web/src/components/ui/toggle.tsx`, `web/src/components/ui/toggle.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [toggle.tsx_kw.md](./toggle.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.730389*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
