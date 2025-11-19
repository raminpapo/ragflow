# File Documentation: import-mcp-form.tsx

## File Metadata
- **Path**: `web/src/pages/profile-setting/mcp/import-mcp-dialog/import-mcp-form.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,848 bytes (1.80 KB)
- **Lines**: 73
- **Words**: 163
- **Characters**: 1,848
- **Last Modified**: 2025-11-19T02:13:24.799588
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import { zodResolver } from '@hookform/resolvers/zod';
import { useForm } from 'react-hook-form';
import { z } from 'zod';

import { FileUploader } from '@/components/file-uploader';
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { FileMimeType, Platform } from '@/constants/common';
import { IModalProps } from '@/interfaces/common';
import { TagRenameId } from '@/pages/add-knowledge/constant';
import { useTranslation } from 'react-i18next';

export function ImportMcpForm({ hideModal, onOk }: IModalProps<any>) {
  const { t } = useTranslation();
  const FormSchema = z.object({
    platform: z
      .string()
      .min(1, {
        message: t('common.namePlaceholder'),
      })
      .trim(),
    fileList: z.array(z.instanceof(File)),
  });

  const form = useForm<z.infer<typeof FormSchema>>({
    resolver: zodResolver(FormSchema),
    defaultValues: { platform: Platform.RAGFlow },
  });

  async function onSubmit(data: z.infer<typeof FormSchema>) {
    const ret = await onOk?.(data);
    if (ret) {
      hideModal?.();
    }
  }

  return (
    <Form {...form}>
      <form
        onSubmit={form.handleSubmit(onSubmit)}
        className="space-y-6"
        id={TagRenameId}
      >
        <FormField
          control={form.control}
          name="fileList"
          render={({ field }) => (
            <FormItem>
              <FormLabel>{t('common.name')}</FormLabel>
              <FormControl>
                <FileUploader
                  value={field.value}
                  onValueChange={field.onChange}
                  accept={{ '*.json': [FileMimeType.Json] }}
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

This is a TypeScript React Component located at `web/src/pages/profile-setting/mcp/import-mcp-dialog/import-mcp-form.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): ImportMcpForm
**Imports** (8): @hookform/resolvers/zod, react-hook-form, zod, @/components/file-uploader, @/constants/common, @/interfaces/common, @/pages/add-knowledge/constant, react-i18next

## Detailed Component Breakdown

### Component/Function: `ImportMcpForm`

### Component/Function: `FormSchema`


## Dependencies & Imports

- `@/components/file-uploader`
- `@/constants/common`
- `@/interfaces/common`
- `@/pages/add-knowledge/constant`
- `@hookform/resolvers/zod`
- `react-hook-form`
- `react-i18next`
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

- Potential test files: `web/src/pages/profile-setting/mcp/import-mcp-dialog/import-mcp-form.tsx`, `web/src/pages/profile-setting/mcp/import-mcp-dialog/import-mcp-form.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [import-mcp-form.tsx_kw.md](./import-mcp-form.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.969387*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
