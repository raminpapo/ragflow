# File Documentation: popover.tsx

## File Metadata
- **Path**: `web/src/components/ui/popover.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,837 bytes (1.79 KB)
- **Lines**: 56
- **Words**: 205
- **Characters**: 1,837
- **Last Modified**: 2025-11-19T02:13:24.473585
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import * as PopoverPrimitive from '@radix-ui/react-popover';
import * as React from 'react';

import { cn } from '@/lib/utils';

const Popover = (props: PopoverPrimitive.PopoverProps) => {
  const { children, open: openState, onOpenChange } = props;
  const [open, setOpen] = React.useState(true);
  React.useEffect(() => {
    setOpen(!!openState);
  }, [openState]);
  const handleOnOpenChange = React.useCallback(
    (e: boolean) => {
      if (onOpenChange) {
        onOpenChange?.(e);
      }
      setOpen(e);
    },
    [onOpenChange],
  );
  return (
    <PopoverPrimitive.Root open={open} onOpenChange={handleOnOpenChange}>
      {children}
    </PopoverPrimitive.Root>
  );
};

const PopoverTrigger = PopoverPrimitive.Trigger;

const PopoverContent = React.forwardRef<
  React.ElementRef<typeof PopoverPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof PopoverPrimitive.Content>
>(({ className, align = 'center', sideOffset = 4, ...props }, ref) => (
  <PopoverPrimitive.Portal>
    <PopoverPrimitive.Content
      ref={ref}
      align={align}
      sideOffset={sideOffset}
      className={cn(
        'z-50 w-72 rounded-md border-0.5 border-border-button bg-bg-base p-4 text-text-primary shadow-lg outline-none',
        'data-[state=open]:animate-in data-[state=closed]:animate-out',
        'data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0',
        'data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-9',
        'data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2',
        className,
      )}
      {...props}
    />
  </PopoverPrimitive.Portal>
));
PopoverContent.displayName = PopoverPrimitive.Content.displayName;

export { Popover, PopoverContent, PopoverTrigger };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/popover.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Imports** (3): @radix-ui/react-popover, react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `Popover`

### Component/Function: `PopoverTrigger`

### Component/Function: `PopoverContent`


## Dependencies & Imports

- `@/lib/utils`
- `@radix-ui/react-popover`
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

- Potential test files: `web/src/components/ui/popover.tsx`, `web/src/components/ui/popover.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [popover.tsx_kw.md](./popover.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.646188*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
