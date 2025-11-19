# File Documentation: tabs-underlined.tsx

## File Metadata
- **Path**: `web/src/components/ui/tabs-underlined.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,965 bytes (1.92 KB)
- **Lines**: 65
- **Words**: 240
- **Characters**: 1,965
- **Last Modified**: 2025-11-19T02:13:24.477585
- **Extension**: `.tsx`

## Original Source

```tsx
import * as TabsPrimitive from '@radix-ui/react-tabs';
import * as React from 'react';

import { cn } from '@/lib/utils';

function Tabs({
  className,
  ...props
}: React.ComponentProps<typeof TabsPrimitive.Root>) {
  return (
    <TabsPrimitive.Root
      data-slot="tabs"
      className={cn('flex flex-col gap-2', className)}
      {...props}
    />
  );
}

function TabsList({
  className,
  ...props
}: React.ComponentProps<typeof TabsPrimitive.List>) {
  return (
    <TabsPrimitive.List
      data-slot="tabs-list"
      className={cn(
        'bg-muted text-muted-foreground inline-flex h-9 w-fit items-center justify-center rounded-lg p-[3px]',
        className,
      )}
      {...props}
    />
  );
}

function TabsTrigger({
  className,
  ...props
}: React.ComponentProps<typeof TabsPrimitive.Trigger>) {
  return (
    <TabsPrimitive.Trigger
      data-slot="tabs-trigger"
      className={cn(
        "data-[state=active]:bg-background dark:data-[state=active]:text-foreground focus-visible:border-ring focus-visible:ring-ring/50 focus-visible:outline-ring dark:data-[state=active]:border-input dark:data-[state=active]:bg-input/30 text-foreground dark:text-muted-foreground inline-flex h-[calc(100%-1px)] flex-1 items-center justify-center gap-1.5 rounded-md border border-transparent px-2 py-1 text-sm font-medium whitespace-nowrap transition-[color,box-shadow] focus-visible:ring-[3px] focus-visible:outline-1 disabled:pointer-events-none disabled:opacity-50 data-[state=active]:shadow-sm [&_svg]:pointer-events-none [&_svg]:shrink-0 [&_svg:not([class*='size-'])]:size-4",
        className,
      )}
      {...props}
    />
  );
}

function TabsContent({
  className,
  ...props
}: React.ComponentProps<typeof TabsPrimitive.Content>) {
  return (
    <TabsPrimitive.Content
      data-slot="tabs-content"
      className={cn('flex-1 outline-none', className)}
      {...props}
    />
  );
}

export { Tabs, TabsContent, TabsList, TabsTrigger };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/tabs-underlined.tsx`.

Contains 0 class(es) and approximately 4 function(s).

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

- Potential test files: `web/src/components/ui/tabs-underlined.tsx`, `web/src/components/ui/tabs-underlined.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [tabs-underlined.tsx_kw.md](./tabs-underlined.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.710922*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
