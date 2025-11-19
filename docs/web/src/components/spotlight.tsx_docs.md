# Documentation: spotlight.tsx

**Path**: `web/src/components/spotlight.tsx`  
**Lines**: 58  
**Size**: 1287 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useIsDarkTheme } from '@/components/theme-provider';
import { cn } from '@/lib/utils';
import { parseColorToRGB } from '@/utils/common-util';
import React from 'react';

interface SpotlightProps {
  className?: string;
  opcity?: number;
  coverage?: number;
  X?: string;
  Y?: string;
  color?: string;
}
/**
 *
 * @param opcity 0~1 default 0.5
 * @param coverage 0~100 default 60
 * @returns
 */
const Spotlight: React.FC<SpotlightProps> = ({
  className,
  opcity = 0.5,
  coverage = 60,
  X = '50%',
  Y = '190%',
  color,
}) => {
  const isDark = useIsDarkTheme();
  let realColor: [number, number, number] | undefined = undefined;
  if (color) {
    realColor = parseColorToRGB(color);
  }
  const rgb = realColor
    ? realColor.join(',')
    : isDark
      ? '255, 255, 255'
      : '194, 221, 243';
  return (
    <div
      className={cn('absolute inset-0 opacity-80 rounded-lg', className)}
      style={{
        backdropFilter: 'blur(30px)',
        zIndex: -1,
      }}
    >
      <div
        className="absolute inset-0"
        style={{
          background: `radial-gradient(circle at ${X} ${Y}, rgba(${rgb},${opcity}) 0%, rgba(${rgb},0) ${coverage}%)`,
          pointerEvents: 'none',
        }}
      ></div>
    </div>
  );
};

export default Spotlight;

```

## Overview

**Imports** (4 total):
```typescript
import { useIsDarkTheme } from '@/components/theme-provider';
import { cn } from '@/lib/utils';
import { parseColorToRGB } from '@/utils/common-util';
import React from 'react';
```

**Interfaces** (1): SpotlightProps

**React Components** (1): Spotlight

**Functions/Constants** (3): Spotlight, isDark, rgb


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (4): @/components/theme-provider, @/lib/utils, @/utils/common-util, react

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_spotlight.tsx`, `spotlight_test.tsx`