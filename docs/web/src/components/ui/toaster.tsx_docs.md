# Documentation: toaster.tsx

**Path**: `web/src/components/ui/toaster.tsx`  
**Lines**: 36  
**Size**: 803 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
'use client';

import { useToast } from '@/components/hooks/use-toast';
import {
  Toast,
  ToastClose,
  ToastDescription,
  ToastProvider,
  ToastTitle,
  ToastViewport,
} from '@/components/ui/toast';

export function Toaster() {
  const { toasts } = useToast();

  return (
    <ToastProvider>
      {toasts.map(function ({ id, title, description, action, ...props }) {
        return (
          <Toast key={id} {...props}>
            <div className="grid gap-1">
              {title && <ToastTitle>{title}</ToastTitle>}
              {description && (
                <ToastDescription>{description}</ToastDescription>
              )}
            </div>
            {action}
            <ToastClose />
          </Toast>
        );
      })}
      <ToastViewport />
    </ToastProvider>
  );
}

```

## Overview

**Imports** (2 total):
```typescript
import { useToast } from '@/components/hooks/use-toast';
import {
```

**Functions/Constants** (1): Toaster


## Detailed Component Walkthrough

### `Toaster`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): @/components/hooks/use-toast

**Related Files in `web/src/components/ui/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_toaster.tsx`, `toaster_test.tsx`