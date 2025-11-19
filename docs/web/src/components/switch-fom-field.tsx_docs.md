# File Documentation: switch-fom-field.tsx

## File Metadata
- **Path**: `web/src/components/switch-fom-field.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,134 bytes (1.11 KB)
- **Lines**: 53
- **Words**: 94
- **Characters**: 1,134
- **Last Modified**: 2025-11-19T02:13:24.464584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/switch-fom-field.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): SwitchFormField
**Imports** (4): @/components/ui/switch, @/lib/utils, react, react-hook-form

## Detailed Component Breakdown

### Component/Function: `SwitchFormField`


## Dependencies & Imports

- `@/components/ui/switch`
- `@/lib/utils`
- `react-hook-form`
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

- Potential test files: `web/src/components/switch-fom-field.tsx`, `web/src/components/switch-fom-field.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [switch-fom-field.tsx_kw.md](./switch-fom-field.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.507704*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
