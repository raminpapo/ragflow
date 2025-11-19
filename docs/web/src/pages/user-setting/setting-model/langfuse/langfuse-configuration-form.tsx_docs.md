# Documentation: langfuse-configuration-form.tsx

**Path**: `web/src/pages/user-setting/setting-model/langfuse/langfuse-configuration-form.tsx`  
**Lines**: 127  
**Size**: 3140 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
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
import { useFetchLangfuseConfig } from '@/hooks/user-setting-hooks';
import { IModalProps } from '@/interfaces/common';
import { useEffect } from 'react';
import { useTranslation } from 'react-i18next';

export const FormId = 'LangfuseConfigurationForm';

export function LangfuseConfigurationForm({ onOk }: IModalProps<any>) {
  const { t } = useTranslation();
  const { data } = useFetchLangfuseConfig();

  const FormSchema = z.object({
    secret_key: z
      .string()
      .min(1, {
        message: t('setting.secretKeyMessage'),
      })
      .trim(),
    public_key: z
      .string()
      .min(1, {
        message: t('setting.publicKeyMessage'),
      })
      .trim(),
    host: z
      .string()
      .min(0, {
        message: t('setting.hostMessage'),
      })
      .trim(),
  });

  const form = useForm<z.infer<typeof FormSchema>>({
    resolver: zodResolver(FormSchema),
    defaultValues: {},
  });

  async function onSubmit(data: z.infer<typeof FormSchema>) {
    onOk?.(data);
  }

  useEffect(() => {
    if (data) {
      form.reset(data);
    }
  }, [data, form]);

  return (
    <Form {...form}>
      <form
        onSubmit={form.handleSubmit(onSubmit)}
        className="space-y-6"
        id={FormId}
      >
        <FormField
          control={form.control}
          name="secret_key"
          render={({ field }) => (
            <FormItem>
              <FormLabel>{t('setting.secretKey')}</FormLabel>
              <FormControl>
                <Input
                  type={'password'}
                  placeholder={t('setting.secretKeyMessage')}
                  {...field}
                  autoComplete="off"
                />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />
        <FormField
          control={form.control}
          name="public_key"
          render={({ field }) => (
            <FormItem>
              <FormLabel>{t('setting.publicKey')}</FormLabel>
              <FormControl>
                <Input
                  type={'password'}
                  placeholder={t('setting.publicKeyMessage')}
                  {...field}
                  autoComplete="off"
                />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />
        <FormField
          control={form.control}
          name="host"
          render={({ field }) => (
            <FormItem>
              <FormLabel>Host</FormLabel>
              <FormControl>
                <Input
                  placeholder={'https://cloud.langfuse.com'}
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

**Imports** (9 total):
```typescript
import { zodResolver } from '@hookform/resolvers/zod';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import {
import { Input } from '@/components/ui/input';
import { useFetchLangfuseConfig } from '@/hooks/user-setting-hooks';
import { IModalProps } from '@/interfaces/common';
import { useEffect } from 'react';
import { useTranslation } from 'react-i18next';
```

**Functions/Constants** (5): FormId, LangfuseConfigurationForm, FormSchema, form, onSubmit


## Detailed Component Walkthrough

### `LangfuseConfigurationForm`
**Type**: Function/Component
**Parameters**: `{ onOk }: IModalProps<any>`

### `onSubmit`
**Type**: Function/Component
**Parameters**: `data: z.infer<typeof FormSchema>`


## Dependencies and Relationships

**External Dependencies** (8): @hookform/resolvers/zod, react-hook-form, zod, @/components/ui/input, @/hooks/user-setting-hooks, @/interfaces/common, react, react-i18next

**Related Files in `web/src/pages/user-setting/setting-model/langfuse/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_langfuse-configuration-form.tsx`, `langfuse-configuration-form_test.tsx`