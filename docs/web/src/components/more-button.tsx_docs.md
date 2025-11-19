# Documentation: more-button.tsx

**Path**: `web/src/components/more-button.tsx`  
**Lines**: 21  
**Size**: 528 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { cn } from '@/lib/utils';
import { Ellipsis } from 'lucide-react';
import React from 'react';
import { Button, ButtonProps } from './ui/button';

export const MoreButton = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, size, ...props }, ref) => {
    return (
      <Button
        ref={ref}
        variant="ghost"
        size={size || 'icon'}
        className={cn('invisible group-hover:visible size-3.5', className)}
        {...props}
      >
        <Ellipsis />
      </Button>
    );
  },
);

```

## Overview

**Imports** (4 total):
```typescript
import { cn } from '@/lib/utils';
import { Ellipsis } from 'lucide-react';
import React from 'react';
import { Button, ButtonProps } from './ui/button';
```

**Functions/Constants** (1): MoreButton


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (3): @/lib/utils, lucide-react, react
**Relative Imports** (1): ./ui/button

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_more-button.tsx`, `more-button_test.tsx`