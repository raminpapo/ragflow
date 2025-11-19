# File Documentation: tabs.tsx

## File Metadata
- **Path**: `web/src/components/ui/tabs.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,928 bytes (1.88 KB)
- **Lines**: 60
- **Words**: 221
- **Characters**: 1,928
- **Last Modified**: 2025-11-19T02:13:24.477585
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import * as TabsPrimitive from '@radix-ui/react-tabs';
import * as React from 'react';

import { cn } from '@/lib/utils';

const Tabs = TabsPrimitive.Root;

const TabsList = React.forwardRef<
  React.ElementRef<typeof TabsPrimitive.List>,
  React.ComponentPropsWithoutRef<typeof TabsPrimitive.List>
>(({ className, ...props }, ref) => (
  <TabsPrimitive.List
    ref={ref}
    className={cn(
      'inline-flex h-10 items-center justify-center rounded-md  p-1 bg-bg-card',
      className,
    )}
    {...props}
  />
));
TabsList.displayName = TabsPrimitive.List.displayName;

const TabsTrigger = React.forwardRef<
  React.ElementRef<typeof TabsPrimitive.Trigger>,
  React.ComponentPropsWithoutRef<typeof TabsPrimitive.Trigger>
>(({ className, ...props }, ref) => (
  <TabsPrimitive.Trigger
    ref={ref}
    className={cn(
      'inline-flex items-center justify-center whitespace-nowrap rounded-sm px-3 py-1.5',
      'text-sm font-medium ring-offset-background transition-all',
      'focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2',
      'disabled:pointer-events-none disabled:opacity-50',
      'data-[state=active]:bg-bg-base data-[state=active]:text-text-primary data-[state=active]:shadow-sm',
      className,
    )}
    {...props}
  />
));
TabsTrigger.displayName = TabsPrimitive.Trigger.displayName;

const TabsContent = React.forwardRef<
  React.ElementRef<typeof TabsPrimitive.Content>,
  React.ComponentPropsWithoutRef<typeof TabsPrimitive.Content>
>(({ className, ...props }, ref) => (
  <TabsPrimitive.Content
    ref={ref}
    className={cn(
      'mt-2 ring-offset-background focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2',
      className,
    )}
    {...props}
  />
));
TabsContent.displayName = TabsPrimitive.Content.displayName;

export { Tabs, TabsContent, TabsList, TabsTrigger };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/tabs.tsx`.

## Structure Analysis

**Imports** (3): @radix-ui/react-tabs, react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `Tabs`

### Component/Function: `TabsList`

### Component/Function: `TabsTrigger`

### Component/Function: `TabsContent`


## Dependencies & Imports

- `@/lib/utils`
- `@radix-ui/react-tabs`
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

- Potential test files: `web/src/components/ui/tabs.tsx`, `web/src/components/ui/tabs.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [tabs.tsx_kw.md](./tabs.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.714126*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
