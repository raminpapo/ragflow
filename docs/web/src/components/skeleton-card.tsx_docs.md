# Documentation: skeleton-card.tsx

**Path**: `web/src/components/skeleton-card.tsx`  
**Lines**: 17  
**Size**: 496 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (2 total):
```typescript
import { Skeleton } from '@/components/ui/skeleton';
import { cn } from '@/lib/utils';
```

**Type Definitions** (1): SkeletonCardProps

**Functions/Constants** (1): SkeletonCard


## Detailed Component Walkthrough

### `SkeletonCard`
**Type**: Function/Component
**Parameters**: `props: SkeletonCardProps`


## Dependencies and Relationships

**External Dependencies** (2): @/components/ui/skeleton, @/lib/utils

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_skeleton-card.tsx`, `skeleton-card_test.tsx`