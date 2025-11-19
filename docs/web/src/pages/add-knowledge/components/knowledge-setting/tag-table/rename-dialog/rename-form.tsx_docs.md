# File Documentation: rename-form.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-setting/tag-table/rename-dialog/rename-form.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,984 bytes (1.94 KB)
- **Lines**: 84
- **Words**: 172
- **Characters**: 1,984
- **Last Modified**: 2025-11-19T02:13:24.545585
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import { zodResolver } from '@hookform/resolvers/zod';
import { useForm } from 'react-hook-form';
import { z } from 'zod';

import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { useRenameTag } from '@/hooks/knowledge-hooks';
import { IModalProps } from '@/interfaces/common';
import { TagRenameId } from '@/pages/add-knowledge/constant';
import { useEffect } from 'react';
import { useTranslation } from 'react-i18next';

export function RenameForm({
  initialName,
  hideModal,
}: IModalProps<any> & { initialName: string }) {
  const { t } = useTranslation();
  const FormSchema = z.object({
    name: z
      .string()
      .min(1, {
        message: t('common.namePlaceholder'),
      })
      .trim(),
  });

  const form = useForm<z.infer<typeof FormSchema>>({
    resolver: zodResolver(FormSchema),
    defaultValues: {
      name: '',
    },
  });

  const { renameTag } = useRenameTag();

  async function onSubmit(data: z.infer<typeof FormSchema>) {
    const ret = await renameTag({ fromTag: initialName, toTag: data.name });
    if (ret) {
      hideModal?.();
    }
  }

  useEffect(() => {
    form.setValue('name', initialName);
  }, [form, initialName]);

  return (
    <Form {...form}>
      <form
        onSubmit={form.handleSubmit(onSubmit)}
        className="space-y-6"
        id={TagRenameId}
      >
        <FormField
          control={form.control}
          name="name"
          render={({ field }) => (
            <FormItem>
              <FormLabel>{t('common.name')}</FormLabel>
              <FormControl>
                <Input
                  placeholder={t('common.namePlaceholder')}
                  {...field}
                  autoComplete="off"
                />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />
      </form>
    </Form>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-setting/tag-table/rename-dialog/rename-form.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): RenameForm
**Imports** (9): @hookform/resolvers/zod, react-hook-form, zod, @/components/ui/input, @/hooks/knowledge-hooks, @/interfaces/common, @/pages/add-knowledge/constant, react, react-i18next

## Detailed Component Breakdown

### Component/Function: `RenameForm`

### Component/Function: `FormSchema`


## Dependencies & Imports

- `@/components/ui/input`
- `@/hooks/knowledge-hooks`
- `@/interfaces/common`
- `@/pages/add-knowledge/constant`
- `@hookform/resolvers/zod`
- `react-hook-form`
- `react-i18next`
- `react`
- `zod`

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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-setting/tag-table/rename-dialog/rename-form.tsx`, `web/src/pages/add-knowledge/components/knowledge-setting/tag-table/rename-dialog/rename-form.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [rename-form.tsx_kw.md](./rename-form.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.469261*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
