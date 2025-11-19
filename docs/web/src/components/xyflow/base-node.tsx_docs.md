# File Documentation: base-node.tsx

## File Metadata
- **Path**: `web/src/components/xyflow/base-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 503 bytes (0.49 KB)
- **Lines**: 22
- **Words**: 48
- **Characters**: 503
- **Last Modified**: 2025-11-19T02:13:24.480585
- **Extension**: `.tsx`

## Original Source

```tsx
import { forwardRef, HTMLAttributes } from 'react';

import { cn } from '@/lib/utils';

export const BaseNode = forwardRef<
  HTMLDivElement,
  HTMLAttributes<HTMLDivElement> & { selected?: boolean }
>(({ className, selected, ...props }, ref) => (
  <div
    ref={ref}
    className={cn(
      'relative rounded bg-card text-card-foreground',
      className,
      selected ? 'border-muted-foreground shadow-lg' : '',
    )}
    tabIndex={0}
    {...props}
  />
));

BaseNode.displayName = 'BaseNode';

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/xyflow/base-node.tsx`.

## Structure Analysis

**Exports** (1): BaseNode
**Imports** (2): react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `BaseNode`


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

- Potential test files: `web/src/components/xyflow/base-node.tsx`, `web/src/components/xyflow/base-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [base-node.tsx_kw.md](./base-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.747234*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
