# File Documentation: slider.tsx

## File Metadata
- **Path**: `web/src/components/ui/slider.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,659 bytes (1.62 KB)
- **Lines**: 50
- **Words**: 188
- **Characters**: 1,659
- **Last Modified**: 2025-11-19T02:13:24.476585
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import * as SliderPrimitive from '@radix-ui/react-slider';
import * as React from 'react';

import { cn } from '@/lib/utils';

const Slider = React.forwardRef<
  React.ElementRef<typeof SliderPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof SliderPrimitive.Root>
>(({ className, ...props }, ref) => (
  <SliderPrimitive.Root
    ref={ref}
    className={cn(
      'relative flex w-full touch-none select-none items-center',
      className,
    )}
    {...props}
  >
    <SliderPrimitive.Track className="relative h-2 w-full grow overflow-hidden rounded-full bg-colors-background-inverse-strong">
      <SliderPrimitive.Range className="absolute h-full bg-primary" />
    </SliderPrimitive.Track>
    <SliderPrimitive.Thumb className="block h-5 w-5 rounded-full border-2 border-primary bg-colors-text-core-standard ring-offset-background transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50" />
  </SliderPrimitive.Root>
));
Slider.displayName = SliderPrimitive.Root.displayName;

type SliderProps = Omit<
  React.ComponentPropsWithoutRef<typeof SliderPrimitive.Root>,
  'onChange' | 'value'
> & { onChange: (value: number) => void; value: number };

const FormSlider = React.forwardRef<
  React.ElementRef<typeof SliderPrimitive.Root>,
  SliderProps
>(({ onChange, value, ...props }, ref) => (
  <Slider
    ref={ref}
    {...props}
    value={[value]}
    onValueChange={(vals) => {
      onChange(vals[0]);
    }}
  ></Slider>
));

Slider.displayName = SliderPrimitive.Root.displayName;

export { FormSlider, Slider };

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/slider.tsx`.

## Structure Analysis

**Imports** (3): @radix-ui/react-slider, react, @/lib/utils

## Detailed Component Breakdown

### Component/Function: `Slider`

### Component/Function: `FormSlider`


## Dependencies & Imports

- `@/lib/utils`
- `@radix-ui/react-slider`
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

- Potential test files: `web/src/components/ui/slider.tsx`, `web/src/components/ui/slider.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [slider.tsx_kw.md](./slider.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.690329*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
