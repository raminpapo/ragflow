# File Documentation: progress.tsx

## File Metadata
- **Path**: `web/src/components/ui/progress.tsx`
- **Type**: TypeScript React Component
- **Size**: 806 bytes (0.79 KB)
- **Lines**: 29
- **Words**: 87
- **Characters**: 806
- **Last Modified**: 2025-11-19T02:13:24.473585
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import * as ProgressPrimitive from '@radix-ui/react-progress';
import * as React from 'react';

import { cn } from '@/lib/utils';

const Progress = React.forwardRef<
  React.ElementRef<typeof ProgressPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof ProgressPrimitive.Root>
>(({ className, value, ...props }, ref) => (
  <ProgressPrimitive.Root
    ref={ref}
    className={cn(
      'relative h-4 w-full overflow-hidden rounded-full bg-bg-accent',
      className,
    )}
    {...props}
  >
    <ProgressPrimitive.Indicator
      className="h-full w-full flex-1 bg-accent-primary transition-all"
      style={{ transform: `translateX(-${100 - (value || 0)}%)` }}
    />
  </ProgressPrimitive.Root>
));
Progress.displayName = ProgressPrimitive.Root.displayName;

export { Progress };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/progress.tsx`.

## Structure Analysis

**Imports** (3): @radix-ui/react-progress, react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `Progress`


## Dependencies & Imports

- `@/lib/utils`
- `@radix-ui/react-progress`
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

- Potential test files: `web/src/components/ui/progress.tsx`, `web/src/components/ui/progress.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [progress.tsx_kw.md](./progress.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.649039*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
