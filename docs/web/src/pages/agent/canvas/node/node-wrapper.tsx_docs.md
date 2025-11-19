# Documentation: node-wrapper.tsx

**Path**: `web/src/pages/agent/canvas/node/node-wrapper.tsx`  
**Lines**: 19  
**Size**: 504 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { cn } from '@/lib/utils';
import { HTMLAttributes } from 'react';

type IProps = HTMLAttributes<HTMLDivElement> & { selected?: boolean };

export function NodeWrapper({ children, className, selected }: IProps) {
  return (
    <section
      className={cn(
        'bg-bg-component p-2.5 rounded-md w-[200px] border border-border-button text-xs group hover:shadow-md',
        { 'border border-accent-primary': selected },
        className,
      )}
    >
      {children}
    </section>
  );
}

```

## Overview

**Imports** (2 total):
```typescript
import { cn } from '@/lib/utils';
import { HTMLAttributes } from 'react';
```

**Type Definitions** (1): IProps

**Functions/Constants** (1): NodeWrapper


## Detailed Component Walkthrough

### `NodeWrapper`
**Type**: Function/Component
**Parameters**: `{ children, className, selected }: IProps`


## Dependencies and Relationships

**External Dependencies** (2): @/lib/utils, react

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_node-wrapper.tsx`, `node-wrapper_test.tsx`