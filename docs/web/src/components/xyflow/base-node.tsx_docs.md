# Documentation: base-node.tsx

**Path**: `web/src/components/xyflow/base-node.tsx`  
**Lines**: 22  
**Size**: 503 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (2 total):
```typescript
import { forwardRef, HTMLAttributes } from 'react';
import { cn } from '@/lib/utils';
```

**Functions/Constants** (1): BaseNode


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (2): react, @/lib/utils

**Related Files in `web/src/components/xyflow/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_base-node.tsx`, `base-node_test.tsx`