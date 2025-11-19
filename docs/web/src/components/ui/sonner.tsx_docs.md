# Documentation: sonner.tsx

**Path**: `web/src/components/ui/sonner.tsx`  
**Lines**: 32  
**Size**: 902 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (2 total):
```typescript
import { useTheme } from 'next-themes';
import { Toaster as Sonner } from 'sonner';
```

**Type Definitions** (1): ToasterProps

**Functions/Constants** (1): Toaster


## Detailed Component Walkthrough

### `Toaster`
**Type**: Function/Component
**Parameters**: `{ ...props }: ToasterProps`


## Dependencies and Relationships

**External Dependencies** (2): next-themes, sonner

**Related Files in `web/src/components/ui/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_sonner.tsx`, `sonner_test.tsx`