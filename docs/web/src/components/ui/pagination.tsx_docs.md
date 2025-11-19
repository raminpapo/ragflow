# File Documentation: pagination.tsx

## File Metadata
- **Path**: `web/src/components/ui/pagination.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,744 bytes (2.68 KB)
- **Lines**: 118
- **Words**: 252
- **Characters**: 2,744
- **Last Modified**: 2025-11-19T02:13:24.473585
- **Extension**: `.tsx`

## Original Source

```tsx
import { ChevronLeft, ChevronRight, MoreHorizontal } from 'lucide-react';
import * as React from 'react';

import { ButtonProps, buttonVariants } from '@/components/ui/button';
import { cn } from '@/lib/utils';

const Pagination = ({ className, ...props }: React.ComponentProps<'nav'>) => (
  <nav
    role="navigation"
    aria-label="pagination"
    className={cn('mx-auto flex w-full justify-center', className)}
    {...props}
  />
);
Pagination.displayName = 'Pagination';

const PaginationContent = React.forwardRef<
  HTMLUListElement,
  React.ComponentProps<'ul'>
>(({ className, ...props }, ref) => (
  <ul
    ref={ref}
    className={cn('flex flex-row items-center gap-1', className)}
    {...props}
  />
));
PaginationContent.displayName = 'PaginationContent';

const PaginationItem = React.forwardRef<
  HTMLLIElement,
  React.ComponentProps<'li'>
>(({ className, ...props }, ref) => (
  <li ref={ref} className={cn('', className)} {...props} />
));
PaginationItem.displayName = 'PaginationItem';

type PaginationLinkProps = {
  isActive?: boolean;
} & Pick<ButtonProps, 'size'> &
  React.ComponentProps<'a'>;

const PaginationLink = ({
  className,
  isActive,
  size = 'icon',
  ...props
}: PaginationLinkProps) => (
  <a
    href="#"
    aria-current={isActive ? 'page' : undefined}
    className={cn(
      'size-8',
      buttonVariants({
        variant: isActive ? 'outline' : 'ghost',
        size,
      }),
      className,
    )}
    {...props}
  />
);
PaginationLink.displayName = 'PaginationLink';

const PaginationPrevious = ({
  className,
  ...props
}: React.ComponentProps<typeof PaginationLink>) => (
  <PaginationLink
    aria-label="Go to previous page"
    size="default"
    className={cn('gap-1 pl-2.5', className)}
    {...props}
  >
    <ChevronLeft className="size-4" />
  </PaginationLink>
);
PaginationPrevious.displayName = 'PaginationPrevious';

const PaginationNext = ({
  className,
  ...props
}: React.ComponentProps<typeof PaginationLink>) => (
  <PaginationLink
    aria-label="Go to next page"
    size="default"
    className={cn('gap-1 pr-2.5', className)}
    {...props}
  >
    <ChevronRight className="size-4" />
  </PaginationLink>
);
PaginationNext.displayName = 'PaginationNext';

const PaginationEllipsis = ({
  className,
  ...props
}: React.ComponentProps<'span'>) => (
  <span
    aria-hidden
    className={cn('flex items-center justify-center', className)}
    {...props}
  >
    <MoreHorizontal className="h-4 w-4" />
    <span className="sr-only">More pages</span>
  </span>
);
PaginationEllipsis.displayName = 'PaginationEllipsis';

export {
  Pagination,
  PaginationContent,
  PaginationEllipsis,
  PaginationItem,
  PaginationLink,
  PaginationNext,
  PaginationPrevious,
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/pagination.tsx`.

Contains 0 class(es) and approximately 5 function(s).

## Structure Analysis

**Imports** (4): lucide-react, react, @/components/ui/button, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `Pagination`

### Component/Function: `PaginationContent`

### Component/Function: `PaginationItem`

### Component/Function: `PaginationLink`

### Component/Function: `PaginationPrevious`

### Component/Function: `PaginationNext`

### Component/Function: `PaginationEllipsis`


## Dependencies & Imports

- `@/components/ui/button`
- `@/lib/utils`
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

- Potential test files: `web/src/components/ui/pagination.tsx`, `web/src/components/ui/pagination.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [pagination.tsx_kw.md](./pagination.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.643179*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
