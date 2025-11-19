# Documentation: popover.tsx

**Path**: `web/src/components/ui/popover.tsx`  
**Lines**: 56  
**Size**: 1837 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (3 total):
```typescript
import * as PopoverPrimitive from '@radix-ui/react-popover';
import * as React from 'react';
import { cn } from '@/lib/utils';
```

**Functions/Constants** (4): Popover, handleOnOpenChange, PopoverTrigger, PopoverContent


## Detailed Component Walkthrough

### `Popover`
**Type**: Function/Component
**Parameters**: `props: PopoverPrimitive.PopoverProps`


## Dependencies and Relationships

**External Dependencies** (3): @radix-ui/react-popover, react, @/lib/utils

**Related Files in `web/src/components/ui/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_popover.tsx`, `popover_test.tsx`