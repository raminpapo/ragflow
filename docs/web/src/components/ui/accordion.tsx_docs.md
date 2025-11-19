# Documentation: accordion.tsx

**Path**: `web/src/components/ui/accordion.tsx`  
**Lines**: 72  
**Size**: 2161 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (4 total):
```typescript
import * as AccordionPrimitive from '@radix-ui/react-accordion';
import { ChevronDownIcon } from 'lucide-react';
import * as React from 'react';
import { cn } from '@/lib/utils';
```

**Functions/Constants** (4): Accordion, AccordionItem, AccordionTrigger, AccordionContent


## Detailed Component Walkthrough

### `Accordion`
**Type**: Function/Component
**Parameters**: `{
  ...props
}: React.ComponentProps<typeof AccordionPrimitive.Root>`

### `AccordionItem`
**Type**: Function/Component
**Parameters**: `{
  className,
  ...props
}: React.ComponentProps<typeof AccordionPrimitive.Item>`

### `AccordionTrigger`
**Type**: Function/Component
**Parameters**: `{
  className,
  children,
  hideDownIcon = false,
  ...props
}: React.ComponentProps<typeof AccordionPrimitive.Trigger> & {
  hideDownIcon?: boolean;
}`

### `AccordionContent`
**Type**: Function/Component
**Parameters**: `{
  className,
  children,
  ...props
}: React.ComponentProps<typeof AccordionPrimitive.Content>`


## Dependencies and Relationships

**External Dependencies** (4): @radix-ui/react-accordion, lucide-react, react, @/lib/utils

**Related Files in `web/src/components/ui/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_accordion.tsx`, `accordion_test.tsx`