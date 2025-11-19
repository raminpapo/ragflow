# File Documentation: underline-tabs.tsx

## File Metadata
- **Path**: `web/src/components/originui/underline-tabs.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,361 bytes (1.33 KB)
- **Lines**: 41
- **Words**: 155
- **Characters**: 1,361
- **Last Modified**: 2025-11-19T02:13:24.452584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/originui/underline-tabs.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): UnderlineTabsList, UnderlineTabsTrigger
**Imports** (4): @/lib/utils, @radix-ui/react-tabs, react, ../ui/tabs

## Detailed Component Breakdown

### Component/Function: `UnderlineTabsList`

### Component/Function: `UnderlineTabsList`

### Component/Function: `UnderlineTabsTrigger`

### Component/Function: `UnderlineTabsTrigger`


## Dependencies & Imports

- `../ui/tabs`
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

- Potential test files: `web/src/components/originui/underline-tabs.tsx`, `web/src/components/originui/underline-tabs.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [underline-tabs.tsx_kw.md](./underline-tabs.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.399955*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
