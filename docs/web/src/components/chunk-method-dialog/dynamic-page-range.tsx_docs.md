# File Documentation: dynamic-page-range.tsx

## File Metadata
- **Path**: `web/src/components/chunk-method-dialog/dynamic-page-range.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,668 bytes (2.61 KB)
- **Lines**: 91
- **Words**: 200
- **Characters**: 2,668
- **Last Modified**: 2025-11-19T02:13:24.398584
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import { Button } from '@/components/ui/button';
import {
  FormControl,
  FormDescription,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { Plus, X } from 'lucide-react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { Separator } from '../ui/separator';

export function DynamicPageRange() {
  const { t } = useTranslation();
  const form = useFormContext();

  const { fields, remove, append } = useFieldArray({
    name: 'parser_config.pages',
    control: form.control,
  });

  return (
    <div>
      <FormLabel tooltip={t('knowledgeDetails.pageRangesTip')}>
        {t('knowledgeDetails.pageRanges')}
      </FormLabel>
      {fields.map((field, index) => {
        const typeField = `parser_config.pages.${index}.from`;
        return (
          <div key={field.id} className="flex items-center gap-2 pt-2">
            <FormField
              control={form.control}
              name={typeField}
              render={({ field }) => (
                <FormItem className="w-2/5">
                  <FormDescription />
                  <FormControl>
                    <Input
                      type="number"
                      placeholder={t('common.pleaseInput')}
                      className="!m-0"
                      {...field}
                    />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />
            <Separator className="w-3 "></Separator>
            <FormField
              control={form.control}
              name={`parser_config.pages.${index}.to`}
              render={({ field }) => (
                <FormItem className="flex-1">
                  <FormDescription />
                  <FormControl>
                    <Input
                      type="number"
                      placeholder={t('common.pleaseInput')}
                      className="!m-0"
                      {...field}
                    />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />
            <Button variant={'ghost'} onClick={() => remove(index)}>
              <X />
            </Button>
          </div>
        );
      })}
      <Button
        onClick={() => append({ from: 1, to: 100 })}
        className="mt-4 border-dashed w-full"
        variant={'outline'}
        type="button"
      >
        <Plus />
        {t('knowledgeDetails.addPage')}
      </Button>
    </div>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/chunk-method-dialog/dynamic-page-range.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): DynamicPageRange
**Imports** (6): @/components/ui/button, @/components/ui/input, lucide-react, react-hook-form, react-i18next, ../ui/separator

## Detailed Component Breakdown

### Component/Function: `DynamicPageRange`


## Dependencies & Imports

- `../ui/separator`
- `@/components/ui/button`
- `@/components/ui/input`
- `lucide-react`
- `react-hook-form`
- `react-i18next`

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

- Potential test files: `web/src/components/chunk-method-dialog/dynamic-page-range.tsx`, `web/src/components/chunk-method-dialog/dynamic-page-range.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [dynamic-page-range.tsx_kw.md](./dynamic-page-range.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.935678*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
