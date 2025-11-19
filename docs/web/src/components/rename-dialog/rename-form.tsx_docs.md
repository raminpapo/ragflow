# File Documentation: rename-form.tsx

## File Metadata
- **Path**: `web/src/components/rename-dialog/rename-form.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,880 bytes (1.84 KB)
- **Lines**: 82
- **Words**: 163
- **Characters**: 1,880
- **Last Modified**: 2025-11-19T02:13:24.460584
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
import { IModalProps } from '@/interfaces/common';
import { TagRenameId } from '@/pages/add-knowledge/constant';
import { useEffect } from 'react';
import { useTranslation } from 'react-i18next';

export function RenameForm({
  initialName,
  hideModal,
  onOk,
}: IModalProps<any> & { initialName?: string }) {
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
    defaultValues: { name: '' },
  });

  async function onSubmit(data: z.infer<typeof FormSchema>) {
    const ret = await onOk?.(data.name);
    if (ret) {
      hideModal?.();
    }
  }

  useEffect(() => {
    if (initialName) {
      form.setValue('name', initialName);
    }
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

This is a TypeScript React Component located at `web/src/components/rename-dialog/rename-form.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): RenameForm
**Imports** (8): @hookform/resolvers/zod, react-hook-form, zod, @/components/ui/input, @/interfaces/common, @/pages/add-knowledge/constant, react, react-i18next

## Detailed Component Breakdown

### Component/Function: `RenameForm`

### Component/Function: `FormSchema`


## Dependencies & Imports

- `@/components/ui/input`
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

- Potential test files: `web/src/components/rename-dialog/rename-form.tsx`, `web/src/components/rename-dialog/rename-form.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [rename-form.tsx_kw.md](./rename-form.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.472923*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
