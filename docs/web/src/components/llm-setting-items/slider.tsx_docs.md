# Documentation: slider.tsx

**Path**: `web/src/components/llm-setting-items/slider.tsx`  
**Lines**: 102  
**Size**: 2631 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (7 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { cn } from '@/lib/utils';
import { useFormContext } from 'react-hook-form';
import { SingleFormSlider } from '../ui/dual-range-slider';
import {
import { NumberInput } from '../ui/input';
import { Switch } from '../ui/switch';
```

**Type Definitions** (1): SliderInputSwitchFormFieldProps

**Functions/Constants** (3): SliderInputSwitchFormField, form, disabled


## Detailed Component Walkthrough

### `SliderInputSwitchFormField`
**Type**: Function/Component
**Parameters**: `{
  max,
  min,
  step,
  label,
  name,
  defaultValue,
  onChange,
  className,
  checkName,
}: SliderInputSwitchFormFieldProps`


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/common-hooks, @/lib/utils, react-hook-form
**Relative Imports** (3): ../ui/dual-range-slider, ../ui/input, ../ui/switch

**Related Files in `web/src/components/llm-setting-items/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_slider.tsx`, `slider_test.tsx`