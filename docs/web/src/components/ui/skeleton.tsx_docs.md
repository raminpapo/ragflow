# Documentation: skeleton.tsx

**Path**: `web/src/components/ui/skeleton.tsx`  
**Lines**: 40  
**Size**: 908 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (1 total):
```typescript
import { cn } from '@/lib/utils';
```

**Functions/Constants** (3): Skeleton, ParagraphSkeleton, CardSkeleton


## Detailed Component Walkthrough

### `Skeleton`
**Type**: Function/Component
**Parameters**: `{
  className,
  ...props
}: React.HTMLAttributes<HTMLDivElement>`

### `ParagraphSkeleton`
**Type**: Function/Component

### `CardSkeleton`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): @/lib/utils

**Related Files in `web/src/components/ui/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_skeleton.tsx`, `skeleton_test.tsx`