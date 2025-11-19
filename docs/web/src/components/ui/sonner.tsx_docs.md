# File Documentation: sonner.tsx

## File Metadata
- **Path**: `web/src/components/ui/sonner.tsx`
- **Type**: TypeScript React Component
- **Size**: 902 bytes (0.88 KB)
- **Lines**: 32
- **Words**: 87
- **Characters**: 902
- **Last Modified**: 2025-11-19T02:13:24.476585
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import { useTheme } from 'next-themes';
import { Toaster as Sonner } from 'sonner';

type ToasterProps = React.ComponentProps<typeof Sonner>;

const Toaster = ({ ...props }: ToasterProps) => {
  const { theme = 'system' } = useTheme();

  return (
    <Sonner
      theme={theme as ToasterProps['theme']}
      className="toaster group"
      toastOptions={{
        classNames: {
          toast:
            'group toast group-[.toaster]:bg-background group-[.toaster]:text-foreground group-[.toaster]:border-border group-[.toaster]:shadow-lg',
          description: 'group-[.toast]:text-muted-foreground',
          actionButton:
            'group-[.toast]:bg-primary group-[.toast]:text-primary-foreground',
          cancelButton:
            'group-[.toast]:bg-muted group-[.toast]:text-muted-foreground',
        },
      }}
      {...props}
    />
  );
};

export { Toaster };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/sonner.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Imports** (2): next-themes, sonner

## Detailed Component Breakdown

### Component/Function: `Toaster`


## Dependencies & Imports

- `next-themes`
- `sonner`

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

- Potential test files: `web/src/components/ui/sonner.tsx`, `web/src/components/ui/sonner.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [sonner.tsx_kw.md](./sonner.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.693225*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
