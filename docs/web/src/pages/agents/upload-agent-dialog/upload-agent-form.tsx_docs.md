# File Documentation: upload-agent-form.tsx

## File Metadata
- **Path**: `web/src/pages/agents/upload-agent-dialog/upload-agent-form.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,943 bytes (1.90 KB)
- **Lines**: 71
- **Words**: 173
- **Characters**: 1,943
- **Last Modified**: 2025-11-19T02:13:24.684587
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
import { FileMimeType } from '@/constants/common';
import { IModalProps } from '@/interfaces/common';
import { TagRenameId } from '@/pages/add-knowledge/constant';
import { NameFormField, NameFormSchema } from '../name-form-field';

export const FormSchema = z.object({
  fileList: z.array(z.instanceof(File)),
  ...NameFormSchema,
});

export type FormSchemaType = z.infer<typeof FormSchema>;
export function UploadAgentForm({ hideModal, onOk }: IModalProps<any>) {
  const form = useForm<z.infer<typeof FormSchema>>({
    resolver: zodResolver(FormSchema),
    defaultValues: { name: '' },
  });

  async function onSubmit(data: FormSchemaType) {
    const ret = await onOk?.(data);
    if (ret) {
      hideModal?.();
    }
  }

  return (
    <Form {...form}>
      <form
        onSubmit={form.handleSubmit(onSubmit)}
        className="space-y-6 w-full text-ellipsis overflow-hidden"
        id={TagRenameId}
      >
        <NameFormField></NameFormField>
        <FormField
          control={form.control}
          name="fileList"
          render={({ field }) => (
            <FormItem>
              <FormLabel required>DSL</FormLabel>
              <FormControl>
                <FileUploader
                  className="w-[calc(100%-40px)] text-ellipsis overflow-hidden"
                  value={field.value}
                  onValueChange={field.onChange}
                  maxFileCount={1}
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

This is a TypeScript React Component located at `web/src/pages/agents/upload-agent-dialog/upload-agent-form.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (3): FormSchema, type, UploadAgentForm
**Imports** (8): @hookform/resolvers/zod, react-hook-form, zod, @/components/file-uploader, @/constants/common, @/interfaces/common, @/pages/add-knowledge/constant, ../name-form-field

## Detailed Component Breakdown

### Component/Function: `FormSchema`

### Component/Function: `UploadAgentForm`


## Dependencies & Imports

- `../name-form-field`
- `@/components/file-uploader`
- `@/constants/common`
- `@/interfaces/common`
- `@/pages/add-knowledge/constant`
- `@hookform/resolvers/zod`
- `react-hook-form`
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

- Potential test files: `web/src/pages/agents/upload-agent-dialog/upload-agent-form.tsx`, `web/src/pages/agents/upload-agent-dialog/upload-agent-form.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

17 keywords identified. See [upload-agent-form.tsx_kw.md](./upload-agent-form.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.824920*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
