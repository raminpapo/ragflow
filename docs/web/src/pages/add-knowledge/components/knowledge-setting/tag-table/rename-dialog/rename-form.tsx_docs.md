# Documentation: rename-form.tsx

**Path**: `web/src/pages/add-knowledge/components/knowledge-setting/tag-table/rename-dialog/rename-form.tsx`  
**Lines**: 84  
**Size**: 1984 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (10 total):
```typescript
import { zodResolver } from '@hookform/resolvers/zod';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import {
import { Input } from '@/components/ui/input';
import { useRenameTag } from '@/hooks/knowledge-hooks';
import { IModalProps } from '@/interfaces/common';
import { TagRenameId } from '@/pages/add-knowledge/constant';
import { useEffect } from 'react';
import { useTranslation } from 'react-i18next';
```

**Functions/Constants** (5): RenameForm, FormSchema, form, onSubmit, ret


## Detailed Component Walkthrough

### `RenameForm`
**Type**: Function/Component
**Parameters**: `{
  initialName,
  hideModal,
}: IModalProps<any> & { initialName: string }`

### `onSubmit`
**Type**: Function/Component
**Parameters**: `data: z.infer<typeof FormSchema>`


## Dependencies and Relationships

**External Dependencies** (9): @hookform/resolvers/zod, react-hook-form, zod, @/components/ui/input, @/hooks/knowledge-hooks, @/interfaces/common, @/pages/add-knowledge/constant, react, react-i18next

**Related Files in `web/src/pages/add-knowledge/components/knowledge-setting/tag-table/rename-dialog/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_rename-form.tsx`, `rename-form_test.tsx`