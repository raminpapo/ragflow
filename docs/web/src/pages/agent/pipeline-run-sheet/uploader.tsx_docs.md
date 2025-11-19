# Documentation: uploader.tsx

**Path**: `web/src/pages/agent/pipeline-run-sheet/uploader.tsx`  
**Lines**: 58  
**Size**: 1493 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
'use client';

import { z } from 'zod';

import { RAGFlowFormItem } from '@/components/ragflow-form';
import { ButtonLoading } from '@/components/ui/button';
import { Form } from '@/components/ui/form';
import { FileUploadDirectUpload } from '@/pages/agent/debug-content/uploader';
import { zodResolver } from '@hookform/resolvers/zod';
import { useForm } from 'react-hook-form';
import { useTranslation } from 'react-i18next';

const formSchema = z.object({
  file: z.record(z.any()),
});

export type FormSchemaType = z.infer<typeof formSchema>;

type UploaderFormProps = {
  ok: (values: FormSchemaType) => void;
  loading: boolean;
};

export function UploaderForm({ ok, loading }: UploaderFormProps) {
  const { t } = useTranslation();
  const form = useForm<FormSchemaType>({
    resolver: zodResolver(formSchema),
    defaultValues: {},
  });

  return (
    <Form {...form}>
      <form onSubmit={form.handleSubmit(ok)} className="space-y-8">
        <RAGFlowFormItem name="file">
          {(field) => {
            return (
              <FileUploadDirectUpload
                value={field.value}
                onChange={field.onChange}
              ></FileUploadDirectUpload>
            );
          }}
        </RAGFlowFormItem>

        <div>
          <ButtonLoading
            type="submit"
            loading={loading}
            className="w-full mt-1"
          >
            {t('flow.run')}
          </ButtonLoading>
        </div>
      </form>
    </Form>
  );
}

```

## Overview

**Imports** (8 total):
```typescript
import { z } from 'zod';
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { ButtonLoading } from '@/components/ui/button';
import { Form } from '@/components/ui/form';
import { FileUploadDirectUpload } from '@/pages/agent/debug-content/uploader';
import { zodResolver } from '@hookform/resolvers/zod';
import { useForm } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
```

**Type Definitions** (2): FormSchemaType, UploaderFormProps

**Functions/Constants** (3): formSchema, UploaderForm, form


## Detailed Component Walkthrough

### `UploaderForm`
**Type**: Function/Component
**Parameters**: `{ ok, loading }: UploaderFormProps`


## Dependencies and Relationships

**External Dependencies** (8): zod, @/components/ragflow-form, @/components/ui/button, @/components/ui/form, @/pages/agent/debug-content/uploader, @hookform/resolvers/zod, react-hook-form, react-i18next

**Related Files in `web/src/pages/agent/pipeline-run-sheet/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_uploader.tsx`, `uploader_test.tsx`