# File Documentation: switch.tsx

## File Metadata
- **Path**: `web/src/components/ui/switch.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,360 bytes (1.33 KB)
- **Lines**: 37
- **Words**: 175
- **Characters**: 1,360
- **Last Modified**: 2025-11-19T02:13:24.477585
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import * as SwitchPrimitives from '@radix-ui/react-switch';
import * as React from 'react';

import { cn } from '@/lib/utils';

const Switch = React.forwardRef<
  React.ElementRef<typeof SwitchPrimitives.Root>,
  React.ComponentPropsWithoutRef<typeof SwitchPrimitives.Root>
>(({ className, ...props }, ref) => (
  <SwitchPrimitives.Root
    className={cn(
      'group/switch inline-flex h-4 w-7 shrink-0 cursor-pointer items-center rounded-full',
      'border-2 border-transparent overflow-hidden transition-colors',
      'focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-primary',
      'disabled:cursor-not-allowed disabled:opacity-50',
      'data-[state=checked]:bg-accent-primary data-[state=unchecked]:bg-text-sub-title',
      className,
    )}
    {...props}
    ref={ref}
  >
    <SwitchPrimitives.Thumb
      className="
        pointer-events-none block w-3 h-3 rounded-full bg-white shadow-lg ring-0 transition-all ease-out
        group-hover/switch:w-4 group-focus-visible/switch:w-4
        data-[state=checked]:translate-x-3 data-[state=unchecked]:translate-x-0
        group-hover/switch:data-[state=checked]:translate-x-2 group-focus-visible/switch:data-[state=checked]:translate-x-2
      "
    />
  </SwitchPrimitives.Root>
));
Switch.displayName = SwitchPrimitives.Root.displayName;

export { Switch };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/switch.tsx`.

## Structure Analysis

**Imports** (3): @radix-ui/react-switch, react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `Switch`


## Dependencies & Imports

- `@/lib/utils`
- `@radix-ui/react-switch`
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

- Potential test files: `web/src/components/ui/switch.tsx`, `web/src/components/ui/switch.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [switch.tsx_kw.md](./switch.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.703244*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
