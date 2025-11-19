# File Documentation: radio-group.tsx

## File Metadata
- **Path**: `web/src/components/ui/radio-group.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,549 bytes (1.51 KB)
- **Lines**: 51
- **Words**: 174
- **Characters**: 1,549
- **Last Modified**: 2025-11-19T02:13:24.473585
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/radio-group.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Imports** (4): @radix-ui/react-radio-group, lucide-react, react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `RadioGroup`

### Component/Function: `RadioGroupItem`


## Dependencies & Imports

- `@/lib/utils`
- `@radix-ui/react-radio-group`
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

- Potential test files: `web/src/components/ui/radio-group.tsx`, `web/src/components/ui/radio-group.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [radio-group.tsx_kw.md](./radio-group.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.652108*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
