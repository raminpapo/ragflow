# File Documentation: toggle-group.tsx

## File Metadata
- **Path**: `web/src/components/ui/toggle-group.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,938 bytes (1.89 KB)
- **Lines**: 74
- **Words**: 197
- **Characters**: 1,938
- **Last Modified**: 2025-11-19T02:13:24.478585
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import * as ToggleGroupPrimitive from '@radix-ui/react-toggle-group';
import { type VariantProps } from 'class-variance-authority';
import * as React from 'react';

import { toggleVariants } from '@/components/ui/toggle';
import { cn } from '@/lib/utils';

const ToggleGroupContext = React.createContext<
  VariantProps<typeof toggleVariants>
>({
  size: 'default',
  variant: 'default',
});

function ToggleGroup({
  className,
  variant,
  size,
  children,
  ...props
}: React.ComponentProps<typeof ToggleGroupPrimitive.Root> &
  VariantProps<typeof toggleVariants>) {
  return (
    <ToggleGroupPrimitive.Root
      data-slot="toggle-group"
      data-variant={variant}
      data-size={size}
      className={cn(
        'group/toggle-group flex w-fit items-center rounded-md data-[variant=outline]:shadow-xs',
        className,
      )}
      {...props}
    >
      <ToggleGroupContext.Provider value={{ variant, size }}>
        {children}
      </ToggleGroupContext.Provider>
    </ToggleGroupPrimitive.Root>
  );
}

function ToggleGroupItem({
  className,
  children,
  variant,
  size,
  ...props
}: React.ComponentProps<typeof ToggleGroupPrimitive.Item> &
  VariantProps<typeof toggleVariants>) {
  const context = React.useContext(ToggleGroupContext);

  return (
    <ToggleGroupPrimitive.Item
      data-slot="toggle-group-item"
      data-variant={context.variant || variant}
      data-size={context.size || size}
      className={cn(
        toggleVariants({
          variant: context.variant || variant,
          size: context.size || size,
        }),
        'min-w-0 flex-1 shrink-0 rounded-none shadow-none first:rounded-l-md last:rounded-r-md focus:z-10 focus-visible:z-10 data-[variant=outline]:border-l-0 data-[variant=outline]:first:border-l',
        className,
      )}
      {...props}
    >
      {children}
    </ToggleGroupPrimitive.Item>
  );
}

export { ToggleGroup, ToggleGroupItem };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/toggle-group.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Imports** (5): @radix-ui/react-toggle-group, class-variance-authority, react, @/components/ui/toggle, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `ToggleGroupContext`

### Component/Function: `ToggleGroup`

### Component/Function: `ToggleGroupItem`


## Dependencies & Imports

- `@/components/ui/toggle`
- `@/lib/utils`
- `@radix-ui/react-toggle-group`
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

- Potential test files: `web/src/components/ui/toggle-group.tsx`, `web/src/components/ui/toggle-group.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [toggle-group.tsx_kw.md](./toggle-group.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.727058*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
