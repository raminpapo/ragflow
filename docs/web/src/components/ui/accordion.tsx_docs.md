# File Documentation: accordion.tsx

## File Metadata
- **Path**: `web/src/components/ui/accordion.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,161 bytes (2.11 KB)
- **Lines**: 72
- **Words**: 224
- **Characters**: 2,161
- **Last Modified**: 2025-11-19T02:13:24.466584
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import * as AccordionPrimitive from '@radix-ui/react-accordion';
import { ChevronDownIcon } from 'lucide-react';
import * as React from 'react';

import { cn } from '@/lib/utils';

function Accordion({
  ...props
}: React.ComponentProps<typeof AccordionPrimitive.Root>) {
  return <AccordionPrimitive.Root data-slot="accordion" {...props} />;
}

function AccordionItem({
  className,
  ...props
}: React.ComponentProps<typeof AccordionPrimitive.Item>) {
  return (
    <AccordionPrimitive.Item
      data-slot="accordion-item"
      className={cn('border-b last:border-b-0', className)}
      {...props}
    />
  );
}

function AccordionTrigger({
  className,
  children,
  hideDownIcon = false,
  ...props
}: React.ComponentProps<typeof AccordionPrimitive.Trigger> & {
  hideDownIcon?: boolean;
}) {
  return (
    <AccordionPrimitive.Header className="flex">
      <AccordionPrimitive.Trigger
        data-slot="accordion-trigger"
        className={cn(
          'focus-visible:border-ring focus-visible:ring-ring/50 flex flex-1 items-start justify-between gap-4 rounded-md py-4 text-left text-sm font-medium transition-all outline-none hover:underline focus-visible:ring-[3px] disabled:pointer-events-none disabled:opacity-50 [&[data-state=open]>svg]:rotate-180',
          className,
        )}
        {...props}
      >
        {children}
        {!hideDownIcon && (
          <ChevronDownIcon className="text-muted-foreground pointer-events-none size-4 shrink-0 translate-y-0.5 transition-transform duration-200" />
        )}
      </AccordionPrimitive.Trigger>
    </AccordionPrimitive.Header>
  );
}

function AccordionContent({
  className,
  children,
  ...props
}: React.ComponentProps<typeof AccordionPrimitive.Content>) {
  return (
    <AccordionPrimitive.Content
      data-slot="accordion-content"
      className="data-[state=closed]:animate-accordion-up data-[state=open]:animate-accordion-down overflow-hidden text-sm"
      {...props}
    >
      <div className={cn('pt-0 pb-4', className)}>{children}</div>
    </AccordionPrimitive.Content>
  );
}

export { Accordion, AccordionContent, AccordionItem, AccordionTrigger };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/accordion.tsx`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Imports** (4): @radix-ui/react-accordion, lucide-react, react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `Accordion`

### Component/Function: `AccordionItem`

### Component/Function: `AccordionTrigger`

### Component/Function: `AccordionContent`


## Dependencies & Imports

- `@/lib/utils`
- `@radix-ui/react-accordion`
- `lucide-react`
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

- Potential test files: `web/src/components/ui/accordion.tsx`, `web/src/components/ui/accordion.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [accordion.tsx_kw.md](./accordion.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.535817*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
