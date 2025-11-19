# Documentation: space.tsx

**Path**: `web/src/components/ui/space.tsx`  
**Lines**: 58  
**Size**: 1201 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
// src/components/ui/space.tsx
import React from 'react';

type Direction = 'horizontal' | 'vertical';
type Size = 'small' | 'middle' | 'large';

interface SpaceProps {
  direction?: Direction;
  size?: Size;
  align?: string;
  justify?: string;
  wrap?: boolean;
  className?: string;
  children: React.ReactNode;
}

const sizeClasses: Record<Size, string> = {
  small: 'gap-2',
  middle: 'gap-4',
  large: 'gap-8',
};

const directionClasses: Record<Direction, string> = {
  horizontal: 'flex-row',
  vertical: 'flex-col',
};

const Space: React.FC<SpaceProps> = ({
  direction = 'horizontal',
  size = 'middle',
  align,
  justify,
  wrap = false,
  className = '',
  children,
}) => {
  const baseClasses = 'flex';
  const directionClass = directionClasses[direction];
  const sizeClass = sizeClasses[size];
  const alignClass = align ? `items-${align}` : '';
  const justifyClass = justify ? `justify-${justify}` : '';
  const wrapClass = wrap ? 'flex-wrap' : '';

  const classes = [
    baseClasses,
    directionClass,
    sizeClass,
    alignClass,
    justifyClass,
    wrapClass,
    className,
  ].join(' ');

  return <div className={classes}>{children}</div>;
};

export default Space;

```

## Overview

**Imports** (1 total):
```typescript
import React from 'react';
```

**Interfaces** (1): SpaceProps

**Type Definitions** (2): Direction, Size

**React Components** (1): Space

**Functions/Constants** (10): sizeClasses, directionClasses, Space, baseClasses, directionClass, sizeClass, alignClass, justifyClass, wrapClass, classes


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (1): react

**Related Files in `web/src/components/ui/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_space.tsx`, `space_test.tsx`