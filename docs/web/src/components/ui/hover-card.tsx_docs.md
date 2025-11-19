# File Documentation: hover-card.tsx

## File Metadata
- **Path**: `web/src/components/ui/hover-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,317 bytes (1.29 KB)
- **Lines**: 30
- **Words**: 172
- **Characters**: 1,317
- **Last Modified**: 2025-11-19T02:13:24.470585
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import * as HoverCardPrimitive from '@radix-ui/react-hover-card';
import * as React from 'react';

import { cn } from '@/lib/utils';

const HoverCard = HoverCardPrimitive.Root;

const HoverCardTrigger = HoverCardPrimitive.Trigger;

const HoverCardContent = React.forwardRef<
  React.ElementRef<typeof HoverCardPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof HoverCardPrimitive.Content>
>(({ className, align = 'center', sideOffset = 4, ...props }, ref) => (
  <HoverCardPrimitive.Content
    ref={ref}
    align={align}
    sideOffset={sideOffset}
    className={cn(
      'z-50 w-fit max-w-96 overflow-auto break-words whitespace-pre-wrap rounded-md border bg-popover p-4 text-popover-foreground shadow-md outline-none data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-hover-card-content-transform-origin]',
      className,
    )}
    {...props}
  />
));
HoverCardContent.displayName = HoverCardPrimitive.Content.displayName;

export { HoverCard, HoverCardContent, HoverCardTrigger };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/hover-card.tsx`.

## Structure Analysis

**Imports** (3): @radix-ui/react-hover-card, react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `HoverCard`

### Component/Function: `HoverCardTrigger`

### Component/Function: `HoverCardContent`


## Dependencies & Imports

- `@/lib/utils`
- `@radix-ui/react-hover-card`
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

- Potential test files: `web/src/components/ui/hover-card.tsx`, `web/src/components/ui/hover-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [hover-card.tsx_kw.md](./hover-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.605830*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
