# Documentation: dynamic-example.tsx

**Path**: `web/src/pages/agent/form/categorize-form/dynamic-example.tsx`  
**Lines**: 69  
**Size**: 1871 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Button } from '@/components/ui/button';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Textarea } from '@/components/ui/textarea';
import { Plus, X } from 'lucide-react';
import { memo } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';

type DynamicExampleProps = { name: string };

const DynamicExample = ({ name }: DynamicExampleProps) => {
  const { t } = useTranslation();
  const form = useFormContext();

  const { fields, append, remove } = useFieldArray({
    name: name,
    control: form.control,
  });

  return (
    <FormItem>
      <FormLabel tooltip={t('flow.msgTip')}>{t('flow.examples')}</FormLabel>
      <div className="space-y-4">
        {fields.map((field, index) => (
          <div key={field.id} className="flex items-start gap-2">
            <FormField
              control={form.control}
              name={`${name}.${index}.value`}
              render={({ field }) => (
                <FormItem className="flex-1">
                  <FormControl>
                    <Textarea {...field}> </Textarea>
                  </FormControl>
                </FormItem>
              )}
            />
            {index === 0 ? (
              <Button
                type="button"
                variant={'ghost'}
                onClick={() => append({ value: '' })}
              >
                <Plus />
              </Button>
            ) : (
              <Button
                type="button"
                variant={'ghost'}
                onClick={() => remove(index)}
              >
                <X />
              </Button>
            )}
          </div>
        ))}
      </div>
      <FormMessage />
    </FormItem>
  );
};

export default memo(DynamicExample);

```

## Overview

**Imports** (7 total):
```typescript
import { Button } from '@/components/ui/button';
import {
import { Textarea } from '@/components/ui/textarea';
import { Plus, X } from 'lucide-react';
import { memo } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
```

**Type Definitions** (1): DynamicExampleProps

**Functions/Constants** (2): DynamicExample, form


## Detailed Component Walkthrough

### `DynamicExample`
**Type**: Function/Component
**Parameters**: `{ name }: DynamicExampleProps`


## Dependencies and Relationships

**External Dependencies** (6): @/components/ui/button, @/components/ui/textarea, lucide-react, react, react-hook-form, react-i18next

**Related Files in `web/src/pages/agent/form/categorize-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_dynamic-example.tsx`, `dynamic-example_test.tsx`