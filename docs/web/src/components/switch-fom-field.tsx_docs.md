# Documentation: switch-fom-field.tsx

**Path**: `web/src/components/switch-fom-field.tsx`  
**Lines**: 53  
**Size**: 1134 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
} from '@/components/ui/form';
import { Switch } from '@/components/ui/switch';
import { cn } from '@/lib/utils';
import { ReactNode } from 'react';
import { useFormContext } from 'react-hook-form';

interface SwitchFormItemProps {
  name: string;
  label: ReactNode;
  vertical?: boolean;
  tooltip?: ReactNode;
}

export function SwitchFormField({
  label,
  name,
  vertical = true,
  tooltip,
}: SwitchFormItemProps) {
  const form = useFormContext();

  return (
    <FormField
      control={form.control}
      name={name}
      render={({ field }) => (
        <FormItem
          className={cn('flex', {
            'gap-2': vertical,
            'flex-col': vertical,
            'justify-between': !vertical,
          })}
        >
          <FormLabel tooltip={tooltip}>{label}</FormLabel>
          <FormControl>
            <Switch
              checked={field.value}
              onCheckedChange={field.onChange}
              aria-readonly
              className="!m-0"
            />
          </FormControl>
        </FormItem>
      )}
    />
  );
}

```

## Overview

**Imports** (5 total):
```typescript
import {
import { Switch } from '@/components/ui/switch';
import { cn } from '@/lib/utils';
import { ReactNode } from 'react';
import { useFormContext } from 'react-hook-form';
```

**Interfaces** (1): SwitchFormItemProps

**Functions/Constants** (2): SwitchFormField, form


## Detailed Component Walkthrough

### `SwitchFormField`
**Type**: Function/Component
**Parameters**: `{
  label,
  name,
  vertical = true,
  tooltip,
}: SwitchFormItemProps`


## Dependencies and Relationships

**External Dependencies** (4): @/components/ui/switch, @/lib/utils, react, react-hook-form

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_switch-fom-field.tsx`, `switch-fom-field_test.tsx`