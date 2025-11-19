# File Documentation: slider.tsx

## File Metadata
- **Path**: `web/src/components/llm-setting-items/slider.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,631 bytes (2.57 KB)
- **Lines**: 102
- **Words**: 191
- **Characters**: 2,631
- **Last Modified**: 2025-11-19T02:13:24.438584
- **Extension**: `.tsx`

## Original Source

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { cn } from '@/lib/utils';
import { useFormContext } from 'react-hook-form';
import { SingleFormSlider } from '../ui/dual-range-slider';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '../ui/form';
import { NumberInput } from '../ui/input';
import { Switch } from '../ui/switch';

type SliderInputSwitchFormFieldProps = {
  max?: number;
  min?: number;
  step?: number;
  name: string;
  label: string;
  defaultValue?: number;
  onChange?: (value: number) => void;
  className?: string;
  checkName: string;
};

export function SliderInputSwitchFormField({
  max,
  min,
  step,
  label,
  name,
  defaultValue,
  onChange,
  className,
  checkName,
}: SliderInputSwitchFormFieldProps) {
  const form = useFormContext();
  const disabled = !form.watch(checkName);
  const { t } = useTranslate('chat');

  return (
    <FormField
      control={form.control}
      name={name}
      defaultValue={defaultValue}
      render={({ field }) => (
        <FormItem>
          <FormLabel tooltip={t(`${label}Tip`)}>{t(label)}</FormLabel>
          <div
            className={cn('flex items-center gap-4 justify-between', className)}
          >
            <FormField
              control={form.control}
              name={checkName}
              render={({ field }) => (
                <FormItem>
                  <FormControl>
                    <Switch
                      checked={field.value}
                      onCheckedChange={field.onChange}
                    />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />
            <FormControl>
              <SingleFormSlider
                {...field}
                onChange={(value: number) => {
                  onChange?.(value);
                  field.onChange(value);
                }}
                max={max}
                min={min}
                step={step}
                disabled={disabled}
              ></SingleFormSlider>
            </FormControl>
            <FormControl>
              <NumberInput
                disabled={disabled}
                className="h-7 w-20"
                max={max}
                min={min}
                step={step}
                {...field}
                onChange={(value: number) => {
                  onChange?.(value);
                  field.onChange(value);
                }}
              ></NumberInput>
            </FormControl>
          </div>
          <FormMessage />
        </FormItem>
      )}
    />
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/llm-setting-items/slider.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): SliderInputSwitchFormField
**Imports** (6): @/hooks/common-hooks, @/lib/utils, react-hook-form, ../ui/dual-range-slider, ../ui/input, ../ui/switch

## Detailed Component Breakdown

### Component/Function: `SliderInputSwitchFormField`


## Dependencies & Imports

- `../ui/dual-range-slider`
- `../ui/input`
- `../ui/switch`
- `@/hooks/common-hooks`
- `@/lib/utils`
- `react-hook-form`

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

- Potential test files: `web/src/components/llm-setting-items/slider.tsx`, `web/src/components/llm-setting-items/slider.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [slider.tsx_kw.md](./slider.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.267914*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
