# File Documentation: skeleton-card.tsx

## File Metadata
- **Path**: `web/src/components/skeleton-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 496 bytes (0.48 KB)
- **Lines**: 17
- **Words**: 67
- **Characters**: 496
- **Last Modified**: 2025-11-19T02:13:24.463584
- **Extension**: `.tsx`

## Original Source

```tsx
import { Skeleton } from '@/components/ui/skeleton';
import { cn } from '@/lib/utils';

type SkeletonCardProps = {
  className?: string;
};
export function SkeletonCard(props: SkeletonCardProps) {
  const { className } = props;
  return (
    <div className={cn('space-y-4', className)}>
      <Skeleton className="h-8 w-full bg-bg-card rounded-lg" />
      <Skeleton className="h-8 w-4/5 bg-bg-card rounded-lg" />
      <Skeleton className="h-8 w-3/5 bg-bg-card rounded-lg" />
    </div>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/skeleton-card.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): SkeletonCard
**Imports** (2): @/components/ui/skeleton, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `SkeletonCard`


## Dependencies & Imports

- `@/components/ui/skeleton`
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

- Potential test files: `web/src/components/skeleton-card.tsx`, `web/src/components/skeleton-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [skeleton-card.tsx_kw.md](./skeleton-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.495640*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
