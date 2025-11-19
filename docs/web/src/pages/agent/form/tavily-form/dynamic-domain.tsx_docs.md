# Documentation: dynamic-domain.tsx

**Path**: `web/src/pages/agent/form/tavily-form/dynamic-domain.tsx`  
**Lines**: 61  
**Size**: 1662 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { BlockButton, Button } from '@/components/ui/button';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { t } from 'i18next';
import { X } from 'lucide-react';
import { ReactNode } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';

type DynamicDomainProps = { name: string; label: ReactNode };

export const DynamicDomain = ({ name, label }: DynamicDomainProps) => {
  const form = useFormContext();

  const { fields, append, remove } = useFieldArray({
    name: name,
    control: form.control,
  });

  return (
    <FormItem>
      <FormLabel>{label}</FormLabel>
      <div className="space-y-4">
        {fields.map((field, index) => (
          <div key={field.id} className="flex">
            <div className="space-y-2 flex-1">
              <FormField
                control={form.control}
                name={`${name}.${index}.value`}
                render={({ field }) => (
                  <FormItem className="flex-1">
                    <FormControl>
                      <Input {...field}></Input>
                    </FormControl>
                  </FormItem>
                )}
              />
            </div>
            <Button
              type="button"
              variant={'ghost'}
              onClick={() => remove(index)}
            >
              <X />
            </Button>
          </div>
        ))}
      </div>
      <FormMessage />
      <BlockButton onClick={() => append({ value: '' })}>
        {t('common.add')}
      </BlockButton>
    </FormItem>
  );
};

```

## Overview

**Imports** (7 total):
```typescript
import { BlockButton, Button } from '@/components/ui/button';
import {
import { Input } from '@/components/ui/input';
import { t } from 'i18next';
import { X } from 'lucide-react';
import { ReactNode } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
```

**Type Definitions** (1): DynamicDomainProps

**Functions/Constants** (2): DynamicDomain, form


## Detailed Component Walkthrough

### `DynamicDomain`
**Type**: Function/Component
**Parameters**: `{ name, label }: DynamicDomainProps`


## Dependencies and Relationships

**External Dependencies** (6): @/components/ui/button, @/components/ui/input, i18next, lucide-react, react, react-hook-form

**Related Files in `web/src/pages/agent/form/tavily-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_dynamic-domain.tsx`, `dynamic-domain_test.tsx`