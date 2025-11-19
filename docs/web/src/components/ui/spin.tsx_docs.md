# File Documentation: spin.tsx

## File Metadata
- **Path**: `web/src/components/ui/spin.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,279 bytes (1.25 KB)
- **Lines**: 59
- **Words**: 147
- **Characters**: 1,279
- **Last Modified**: 2025-11-19T02:13:24.477585
- **Extension**: `.tsx`

## Original Source

```tsx
import { cn } from '@/lib/utils';
import React from 'react';

interface SpinProps {
  spinning?: boolean;
  size?: 'small' | 'default' | 'large';
  className?: string;
  children?: React.ReactNode;
}

const sizeClasses = {
  small: 'w-4 h-4',
  default: 'w-6 h-6',
  large: 'w-8 h-8',
};

const minSizeClasses = {
  small: 'min-w-4 min-h-4',
  default: 'min-w-6 min-h-6',
  large: 'min-w-8 min-h-8',
};

export const Spin: React.FC<SpinProps> = ({
  spinning = true,
  size = 'default',
  className,
  children,
}) => {
  return (
    <div
      className={cn(
        'relative',
        {
          'after:content-[""] after:absolute after:inset-0 after:z-10 after:bg-text-primary/40 after:transition-all after:duration-300 h-full w-full':
            spinning,
        },
        className,
      )}
    >
      {spinning && (
        <div
          className={cn(
            'absolute inset-0 z-10 flex items-center justify-center bg-text-primary/30',
            minSizeClasses[size],
          )}
        >
          <div
            className={cn(
              'rounded-full border-muted-foreground border-2 border-t-transparent animate-spin',
              sizeClasses[size],
            )}
          ></div>
        </div>
      )}
      {children}
    </div>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/spin.tsx`.

## Structure Analysis

**Exports** (1): Spin
**Imports** (2): @/lib/utils, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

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

- Potential test files: `web/src/components/ui/spin.tsx`, `web/src/components/ui/spin.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [spin.tsx_kw.md](./spin.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.699661*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
