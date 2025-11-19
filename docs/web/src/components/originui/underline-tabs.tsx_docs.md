# Documentation: underline-tabs.tsx

**Path**: `web/src/components/originui/underline-tabs.tsx`  
**Lines**: 41  
**Size**: 1361 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
// registry/default/components/comp-430.tsx

import { cn } from '@/lib/utils';
import * as TabsPrimitive from '@radix-ui/react-tabs';
import React from 'react';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '../ui/tabs';

export const UnderlineTabsList = React.forwardRef<
  React.ElementRef<typeof TabsPrimitive.List>,
  React.ComponentPropsWithoutRef<typeof TabsPrimitive.List>
>(function UnderlineTabsList({ className, ...props }, ref) {
  return (
    <TabsList
      ref={ref}
      className={cn(
        'text-foreground h-auto gap-2 rounded-none border-b bg-transparent px-0 py-1',
        className,
      )}
      {...props}
    />
  );
});

export const UnderlineTabsTrigger = React.forwardRef<
  React.ElementRef<typeof TabsPrimitive.Trigger>,
  React.ComponentPropsWithoutRef<typeof TabsPrimitive.Trigger>
>(function UnderlineTabsTrigger({ className, ...props }, ref) {
  return (
    <TabsTrigger
      ref={ref}
      className={cn(
        'hover:bg-accent  hover:text-foreground data-[state=active]:after:bg-primary data-[state=active]:hover:bg-accent relative after:absolute after:inset-x-0 after:bottom-0 after:-mb-1 after:h-0.5 data-[state=active]:bg-transparent data-[state=active]:shadow-none',
        className,
      )}
      {...props}
    />
  );
});

export { Tabs as UnderlineTabs, TabsContent as UnderlineTabsContent };

```

## Overview

**Imports** (4 total):
```typescript
import { cn } from '@/lib/utils';
import * as TabsPrimitive from '@radix-ui/react-tabs';
import React from 'react';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '../ui/tabs';
```

**Functions/Constants** (4): UnderlineTabsList, UnderlineTabsList, UnderlineTabsTrigger, UnderlineTabsTrigger


## Detailed Component Walkthrough

### `UnderlineTabsList`
**Type**: Function/Component
**Parameters**: `{ className, ...props }, ref`

### `UnderlineTabsTrigger`
**Type**: Function/Component
**Parameters**: `{ className, ...props }, ref`


## Dependencies and Relationships

**External Dependencies** (3): @/lib/utils, @radix-ui/react-tabs, react
**Relative Imports** (1): ../ui/tabs

**Related Files in `web/src/components/originui/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_underline-tabs.tsx`, `underline-tabs_test.tsx`