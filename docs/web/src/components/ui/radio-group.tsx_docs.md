# Documentation: radio-group.tsx

**Path**: `web/src/components/ui/radio-group.tsx`  
**Lines**: 51  
**Size**: 1549 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
'use client';

import * as RadioGroupPrimitive from '@radix-ui/react-radio-group';
import { CircleIcon } from 'lucide-react';
import * as React from 'react';

import { cn } from '@/lib/utils';

function RadioGroup({
  className,
  ...props
}: React.ComponentProps<typeof RadioGroupPrimitive.Root>) {
  return (
    <RadioGroupPrimitive.Root
      data-slot="radio-group"
      className={cn('grid gap-3', className)}
      {...props}
    />
  );
}

function RadioGroupItem({
  className,
  ...props
}: React.ComponentProps<typeof RadioGroupPrimitive.Item>) {
  return (
    <RadioGroupPrimitive.Item
      data-slot="radio-group-item"
      className={cn(
        'text-primary aspect-square size-4 shrink-0 rounded-full',
        'transition-all outline-none border border-border-button bg-bg-component',
        'hover:border-border-default hover:bg-border-default',
        'focus-visible:border-border-default focus-visible:bg-border-default',
        'aria-[invalid]:border-state-error aria-[invalid]:bg-state-error/5 aria-[invalid]:text-state-error',
        'disabled:cursor-not-allowed disabled:opacity-50',
        className,
      )}
      {...props}
    >
      <RadioGroupPrimitive.Indicator
        data-slot="radio-group-indicator"
        className="relative flex items-center justify-center"
      >
        <CircleIcon className="fill-current absolute top-1/2 left-1/2 size-2 -translate-x-1/2 -translate-y-1/2" />
      </RadioGroupPrimitive.Indicator>
    </RadioGroupPrimitive.Item>
  );
}

export { RadioGroup, RadioGroupItem };

```

## Overview

**Imports** (4 total):
```typescript
import * as RadioGroupPrimitive from '@radix-ui/react-radio-group';
import { CircleIcon } from 'lucide-react';
import * as React from 'react';
import { cn } from '@/lib/utils';
```

**Functions/Constants** (2): RadioGroup, RadioGroupItem


## Detailed Component Walkthrough

### `RadioGroup`
**Type**: Function/Component
**Parameters**: `{
  className,
  ...props
}: React.ComponentProps<typeof RadioGroupPrimitive.Root>`

### `RadioGroupItem`
**Type**: Function/Component
**Parameters**: `{
  className,
  ...props
}: React.ComponentProps<typeof RadioGroupPrimitive.Item>`


## Dependencies and Relationships

**External Dependencies** (4): @radix-ui/react-radio-group, lucide-react, react, @/lib/utils

**Related Files in `web/src/components/ui/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_radio-group.tsx`, `radio-group_test.tsx`