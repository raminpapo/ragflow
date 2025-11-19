# File Documentation: card.tsx

## File Metadata
- **Path**: `web/src/components/ui/card.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,946 bytes (1.90 KB)
- **Lines**: 91
- **Words**: 193
- **Characters**: 1,946
- **Last Modified**: 2025-11-19T02:13:24.467584
- **Extension**: `.tsx`

## Original Source

```tsx
import * as React from 'react';

import { cn } from '@/lib/utils';

const Card = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn(
      'rounded-lg border-border-button border-0.5 shadow-sm bg-bg-input transition-shadow',
      className,
    )}
    {...props}
  />
));
Card.displayName = 'Card';

const CardHeader = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('flex flex-col space-y-1.5 p-6', className)}
    {...props}
  />
));
CardHeader.displayName = 'CardHeader';

const CardTitle = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn(
      'text-2xl font-semibold leading-none tracking-tight',
      className,
    )}
    {...props}
  />
));
CardTitle.displayName = 'CardTitle';

const CardDescription = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('text-sm text-muted-foreground', className)}
    {...props}
  />
));
CardDescription.displayName = 'CardDescription';

const CardContent = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('p-6 pt-0 transition-shadow', className)}
    {...props}
  />
));
CardContent.displayName = 'CardContent';

const CardFooter = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('flex items-center p-6 pt-0', className)}
    {...props}
  />
));
CardFooter.displayName = 'CardFooter';

export {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/card.tsx`.

## Structure Analysis

**Imports** (2): react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `Card`

### Component/Function: `CardHeader`

### Component/Function: `CardTitle`

### Component/Function: `CardDescription`

### Component/Function: `CardContent`

### Component/Function: `CardFooter`


## Dependencies & Imports

- `@/lib/utils`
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

- Potential test files: `web/src/components/ui/card.tsx`, `web/src/components/ui/card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [card.tsx_kw.md](./card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.575648*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
