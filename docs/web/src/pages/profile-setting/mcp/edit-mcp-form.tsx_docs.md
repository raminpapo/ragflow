# File Documentation: edit-mcp-form.tsx

## File Metadata
- **Path**: `web/src/pages/profile-setting/mcp/edit-mcp-form.tsx`
- **Type**: TypeScript React Component
- **Size**: 4,446 bytes (4.34 KB)
- **Lines**: 172
- **Words**: 325
- **Characters**: 4,446
- **Last Modified**: 2025-11-19T02:13:24.798588
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import { UseFormReturn } from 'react-hook-form';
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
import { RAGFlowSelect } from '@/components/ui/select';
import { IModalProps } from '@/interfaces/common';
import { buildOptions } from '@/utils/form';
import { loader } from '@monaco-editor/react';
import { Dispatch, SetStateAction } from 'react';
import { useTranslation } from 'react-i18next';

loader.config({ paths: { vs: '/vs' } });

export const FormId = 'EditMcpForm';

export enum ServerType {
  SSE = 'sse',
  StreamableHttp = 'streamable-http',
}

const ServerTypeOptions = buildOptions(ServerType);

export function useBuildFormSchema() {
  const { t } = useTranslation();

  const FormSchema = z.object({
    name: z
      .string()
      .min(1, {
        message: t('common.mcp.namePlaceholder'),
      })
      .regex(/^[a-zA-Z0-9_-]{1,64}$/, {
        message: t('common.mcp.nameRequired'),
      })
      .trim(),
    url: z
      .string()
      .url()
      .min(1, {
        message: t('common.mcp.urlPlaceholder'),
      })
      .trim(),
    server_type: z
      .string()
      .min(1, {
        message: t('common.pleaseSelect'),
      })
      .trim(),
    authorization_token: z.string().optional(),
  });

  return FormSchema;
}

export function EditMcpForm({
  form,
  onOk,
  setFieldChanged,
}: IModalProps<any> & {
  form: UseFormReturn<any>;
  setFieldChanged: Dispatch<SetStateAction<boolean>>;
}) {
  const { t } = useTranslation();
  const FormSchema = useBuildFormSchema();

  function onSubmit(data: z.infer<typeof FormSchema>) {
    onOk?.(data);
  }

  return (
    <Form {...form}>
      <form
        onSubmit={form.handleSubmit(onSubmit)}
        className="space-y-6"
        id={FormId}
      >
        <FormField
          control={form.control}
          name="name"
          render={({ field }) => (
            <FormItem>
              <FormLabel required>{t('common.name')}</FormLabel>
              <FormControl>
                <Input
                  placeholder={t('common.mcp.namePlaceholder')}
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
          name="url"
          render={({ field }) => (
            <FormItem>
              <FormLabel required>{t('mcp.url')}</FormLabel>
              <FormControl>
                <Input
                  placeholder={t('common.mcp.urlPlaceholder')}
                  {...field}
                  autoComplete="off"
                  onChange={(e) => {
                    field.onChange(e.target.value.trim());
                    setFieldChanged(true);
                  }}
                />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />
        <FormField
          control={form.control}
          name="server_type"
          render={({ field }) => (
            <FormItem>
              <FormLabel required>{t('mcp.serverType')}</FormLabel>
              <FormControl>
                <RAGFlowSelect
                  {...field}
                  autoComplete="off"
                  options={ServerTypeOptions}
                  onChange={(value) => {
                    field.onChange(value);
                    setFieldChanged(true);
                  }}
                />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />
        <FormField
          control={form.control}
          name="authorization_token"
          render={({ field }) => (
            <FormItem>
              <FormLabel>Authorization Token</FormLabel>
              <FormControl>
                <Input
                  placeholder={t('common.mcp.tokenPlaceholder')}
                  {...field}
                  autoComplete="off"
                  type="password"
                  onChange={(e) => {
                    field.onChange(e.target.value.trim());
                    setFieldChanged(true);
                  }}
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

This is a TypeScript React Component located at `web/src/pages/profile-setting/mcp/edit-mcp-form.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (4): FormId, enum, useBuildFormSchema, EditMcpForm
**Imports** (9): react-hook-form, zod, @/components/ui/input, @/components/ui/select, @/interfaces/common, @/utils/form, @monaco-editor/react, react, react-i18next

## Detailed Component Breakdown

### Component/Function: `FormId`

### Component/Function: `ServerTypeOptions`

### Component/Function: `FormSchema`

### Component/Function: `EditMcpForm`

### Component/Function: `FormSchema`


## Dependencies & Imports

- `@/components/ui/input`
- `@/components/ui/select`
- `@/interfaces/common`
- `@/utils/form`
- `@monaco-editor/react`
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

⚠️ **Security**: This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper handling.

## Related Files

- Potential test files: `web/src/pages/profile-setting/mcp/edit-mcp-form.tsx`, `web/src/pages/profile-setting/mcp/edit-mcp-form.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

16 keywords identified. See [edit-mcp-form.tsx_kw.md](./edit-mcp-form.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.966058*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
