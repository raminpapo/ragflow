# File Documentation: checkbox.tsx

## File Metadata
- **Path**: `web/src/components/ui/checkbox.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,163 bytes (1.14 KB)
- **Lines**: 35
- **Words**: 131
- **Characters**: 1,163
- **Last Modified**: 2025-11-19T02:13:24.468585
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import * as CheckboxPrimitive from '@radix-ui/react-checkbox';
import { Check } from 'lucide-react';
import * as React from 'react';

import { cn } from '@/lib/utils';

const Checkbox = React.forwardRef<
  React.ElementRef<typeof CheckboxPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof CheckboxPrimitive.Root>
>(({ className, ...props }, ref) => (
  <CheckboxPrimitive.Root
    ref={ref}
    className={cn(
      'peer size-4 shrink-0 rounded-sm border border-text-secondary outline-0 transition-colors bg-bg-component',
      'hover:border-border-default hover:bg-border-button',
      'focus-visible:border-border-default focus-visible:bg-border-default',
      'disabled:cursor-not-allowed disabled:opacity-50',
      'data-[state=checked]:text-text-primary data-[state=checked]:border-text-primary',
      className,
    )}
    {...props}
  >
    <CheckboxPrimitive.Indicator
      className={cn('flex items-center justify-center text-current')}
    >
      <Check className="size-3" />
    </CheckboxPrimitive.Indicator>
  </CheckboxPrimitive.Root>
));
Checkbox.displayName = CheckboxPrimitive.Root.displayName;

export { Checkbox };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/checkbox.tsx`.

## Structure Analysis

**Imports** (4): @radix-ui/react-checkbox, lucide-react, react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `Checkbox`


## Dependencies & Imports

- `@/lib/utils`
- `@radix-ui/react-checkbox`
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

- Potential test files: `web/src/components/ui/checkbox.tsx`, `web/src/components/ui/checkbox.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [checkbox.tsx_kw.md](./checkbox.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.579087*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
