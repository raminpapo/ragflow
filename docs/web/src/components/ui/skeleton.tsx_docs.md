# File Documentation: skeleton.tsx

## File Metadata
- **Path**: `web/src/components/ui/skeleton.tsx`
- **Type**: TypeScript React Component
- **Size**: 908 bytes (0.89 KB)
- **Lines**: 40
- **Words**: 104
- **Characters**: 908
- **Last Modified**: 2025-11-19T02:13:24.476585
- **Extension**: `.tsx`

## Original Source

```tsx
import { cn } from '@/lib/utils';

function Skeleton({
  className,
  ...props
}: React.HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      className={cn('animate-pulse rounded-md bg-muted', className)}
      {...props}
    />
  );
}

function ParagraphSkeleton() {
  return (
    <div className="flex items-center space-x-4">
      <Skeleton className="h-12 w-12 rounded-full" />
      <div className="space-y-2">
        <Skeleton className="h-4 w-[250px]" />
        <Skeleton className="h-4 w-[200px]" />
      </div>
    </div>
  );
}

function CardSkeleton() {
  return (
    <div className="flex flex-col space-y-3">
      <Skeleton className="h-[125px] w-[250px] rounded-xl" />
      <div className="space-y-2">
        <Skeleton className="h-4 w-[250px]" />
        <Skeleton className="h-4 w-[200px]" />
      </div>
    </div>
  );
}

export { CardSkeleton, ParagraphSkeleton, Skeleton };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/skeleton.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Imports** (1): @/lib/utils

## Detailed Component Breakdown

### Component/Function: `Skeleton`

### Component/Function: `ParagraphSkeleton`

### Component/Function: `CardSkeleton`


## Dependencies & Imports

- `@/lib/utils`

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

- Potential test files: `web/src/components/ui/skeleton.tsx`, `web/src/components/ui/skeleton.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [skeleton.tsx_kw.md](./skeleton.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.687419*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
