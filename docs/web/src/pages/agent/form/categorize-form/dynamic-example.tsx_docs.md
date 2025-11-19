# File Documentation: dynamic-example.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/categorize-form/dynamic-example.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,871 bytes (1.83 KB)
- **Lines**: 69
- **Words**: 148
- **Characters**: 1,871
- **Last Modified**: 2025-11-19T02:13:24.596586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/categorize-form/dynamic-example.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (6): @/components/ui/button, @/components/ui/textarea, lucide-react, react, react-hook-form, react-i18next

## Detailed Component Breakdown

### Component/Function: `DynamicExample`


## Dependencies & Imports

- `@/components/ui/button`
- `@/components/ui/textarea`
- `lucide-react`
- `react-hook-form`
- `react-i18next`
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

- Potential test files: `web/src/pages/agent/form/categorize-form/dynamic-example.tsx`, `web/src/pages/agent/form/categorize-form/dynamic-example.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [dynamic-example.tsx_kw.md](./dynamic-example.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.968759*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
