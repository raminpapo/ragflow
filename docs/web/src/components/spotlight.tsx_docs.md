# File Documentation: spotlight.tsx

## File Metadata
- **Path**: `web/src/components/spotlight.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,287 bytes (1.26 KB)
- **Lines**: 58
- **Words**: 138
- **Characters**: 1,287
- **Last Modified**: 2025-11-19T02:13:24.463584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

*
 * @param opcity 0~1 default 0.5
 * @param coverage 0~100 default 60
 * @returns

## Structure Analysis

**Exports** (1): Spotlight
**Imports** (4): @/components/theme-provider, @/lib/utils, @/utils/common-util, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/theme-provider`
- `@/lib/utils`
- `@/utils/common-util`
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

- Potential test files: `web/src/components/spotlight.tsx`, `web/src/components/spotlight.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [spotlight.tsx_kw.md](./spotlight.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.501811*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
