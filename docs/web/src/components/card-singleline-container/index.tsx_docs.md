# Documentation: index.tsx

**Path**: `web/src/components/card-singleline-container/index.tsx`  
**Lines**: 42  
**Size**: 1056 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { cn } from '@/lib/utils';
import { isValidElement, PropsWithChildren, ReactNode } from 'react';
import './index.less';

type CardContainerProps = { className?: string } & PropsWithChildren;

export function CardSineLineContainer({
  children,
  className,
}: CardContainerProps) {
  const flattenChildren = (children: ReactNode): ReactNode[] => {
    const result: ReactNode[] = [];

    const traverse = (child: ReactNode) => {
      if (Array.isArray(child)) {
        child.forEach(traverse);
      } else if (isValidElement(child) && child.props.children) {
        result.push(child);
      } else {
        result.push(child);
      }
    };

    traverse(children);
    return result;
  };
  const childArray = flattenChildren(children);
  const childCount = childArray.length;
  console.log(childArray, childCount);

  return (
    <section
      className={cn(
        'grid gap-6 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 2xl:grid-cols-6 single',
        className,
      )}
    >
      {children}
    </section>
  );
}

```

## Overview

**Imports** (3 total):
```typescript
import { cn } from '@/lib/utils';
import { isValidElement, PropsWithChildren, ReactNode } from 'react';
import './index.less';
```

**Type Definitions** (1): CardContainerProps

**Functions/Constants** (6): CardSineLineContainer, flattenChildren, result, traverse, childArray, childCount


## Detailed Component Walkthrough

### `CardSineLineContainer`
**Type**: Function/Component
**Parameters**: `{
  children,
  className,
}: CardContainerProps`

### `flattenChildren`
**Type**: Function/Component
**Parameters**: `children: ReactNode`

### `traverse`
**Type**: Function/Component
**Parameters**: `child: ReactNode`


## Dependencies and Relationships

**External Dependencies** (2): @/lib/utils, react

**Related Files in `web/src/components/card-singleline-container/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`