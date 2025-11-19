# File Documentation: breadcrumb.tsx

## File Metadata
- **Path**: `web/src/components/ui/breadcrumb.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,775 bytes (2.71 KB)
- **Lines**: 119
- **Words**: 267
- **Characters**: 2,775
- **Last Modified**: 2025-11-19T02:13:24.467584
- **Extension**: `.tsx`

## Original Source

```tsx
import { Slot } from '@radix-ui/react-slot';
import { ChevronRight, MoreHorizontal } from 'lucide-react';
import * as React from 'react';

import { cn } from '@/lib/utils';

const Breadcrumb = React.forwardRef<
  HTMLElement,
  React.ComponentPropsWithoutRef<'nav'> & {
    separator?: React.ReactNode;
  }
>(({ ...props }, ref) => <nav ref={ref} aria-label="breadcrumb" {...props} />);
Breadcrumb.displayName = 'Breadcrumb';

const BreadcrumbList = React.forwardRef<
  HTMLOListElement,
  React.ComponentPropsWithoutRef<'ol'>
>(({ className, ...props }, ref) => (
  <ol
    ref={ref}
    className={cn(
      'flex flex-wrap items-center gap-1.5 break-words text-sm text-muted-foreground sm:gap-2.5',
      className,
    )}
    {...props}
  />
));
BreadcrumbList.displayName = 'BreadcrumbList';

const BreadcrumbItem = React.forwardRef<
  HTMLLIElement,
  React.ComponentPropsWithoutRef<'li'>
>(({ className, ...props }, ref) => (
  <li
    ref={ref}
    className={cn(
      'inline-flex items-center gap-1.5 text-text-secondary',
      className,
    )}
    {...props}
  />
));
BreadcrumbItem.displayName = 'BreadcrumbItem';

const BreadcrumbLink = React.forwardRef<
  HTMLAnchorElement,
  React.ComponentPropsWithoutRef<'a'> & {
    asChild?: boolean;
  }
>(({ asChild, className, ...props }, ref) => {
  const Comp = asChild ? Slot : 'a';

  return (
    <Comp
      ref={ref}
      className={cn('transition-colors hover:text-foreground', className)}
      {...props}
    />
  );
});
BreadcrumbLink.displayName = 'BreadcrumbLink';

const BreadcrumbPage = React.forwardRef<
  HTMLSpanElement,
  React.ComponentPropsWithoutRef<'span'>
>(({ className, ...props }, ref) => (
  <span
    ref={ref}
    role="link"
    aria-disabled="true"
    aria-current="page"
    className={cn('font-normal text-foreground', className)}
    {...props}
  />
));
BreadcrumbPage.displayName = 'BreadcrumbPage';

const BreadcrumbSeparator = ({
  children,
  className,
  ...props
}: React.ComponentProps<'li'>) => (
  <li
    role="presentation"
    aria-hidden="true"
    className={cn('[&>svg]:w-3.5 [&>svg]:h-3.5', className)}
    {...props}
  >
    {children ?? <ChevronRight />}
  </li>
);
BreadcrumbSeparator.displayName = 'BreadcrumbSeparator';

const BreadcrumbEllipsis = ({
  className,
  ...props
}: React.ComponentProps<'span'>) => (
  <span
    role="presentation"
    aria-hidden="true"
    className={cn('flex h-9 w-9 items-center justify-center', className)}
    {...props}
  >
    <MoreHorizontal className="h-4 w-4" />
    <span className="sr-only">More</span>
  </span>
);
BreadcrumbEllipsis.displayName = 'BreadcrumbElipssis';

export {
  Breadcrumb,
  BreadcrumbEllipsis,
  BreadcrumbItem,
  BreadcrumbLink,
  BreadcrumbList,
  BreadcrumbPage,
  BreadcrumbSeparator,
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/breadcrumb.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Imports** (4): @radix-ui/react-slot, lucide-react, react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `Breadcrumb`

### Component/Function: `BreadcrumbList`

### Component/Function: `BreadcrumbItem`

### Component/Function: `BreadcrumbLink`

### Component/Function: `Comp`

### Component/Function: `BreadcrumbPage`

### Component/Function: `BreadcrumbSeparator`

### Component/Function: `BreadcrumbEllipsis`


## Dependencies & Imports

- `@/lib/utils`
- `@radix-ui/react-slot`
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

- Potential test files: `web/src/components/ui/breadcrumb.tsx`, `web/src/components/ui/breadcrumb.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

14 keywords identified. See [breadcrumb.tsx_kw.md](./breadcrumb.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.567641*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
