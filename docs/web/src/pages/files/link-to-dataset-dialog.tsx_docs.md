# File Documentation: link-to-dataset-dialog.tsx

## File Metadata
- **Path**: `web/src/pages/files/link-to-dataset-dialog.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,423 bytes (3.34 KB)
- **Lines**: 126
- **Words**: 257
- **Characters**: 3,423
- **Last Modified**: 2025-11-19T02:13:24.769588
- **Extension**: `.tsx`

## Original Source

```tsx
import { ButtonLoading } from '@/components/ui/button';
import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog';
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { MultiSelect } from '@/components/ui/multi-select';
import { useSelectKnowledgeOptions } from '@/hooks/knowledge-hooks';
import { IModalProps } from '@/interfaces/common';
import { zodResolver } from '@hookform/resolvers/zod';
import { Link2 } from 'lucide-react';
import { useForm } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';
import { UseHandleConnectToKnowledgeReturnType } from './hooks';

const FormId = 'LinkToDatasetForm';

const FormSchema = z.object({
  knowledgeIds: z.array(z.string()).min(0, {
    message: 'Username must be at least 1 characters.',
  }),
});

function LinkToDatasetForm({
  initialConnectedIds,
  onConnectToKnowledgeOk,
}: Pick<
  UseHandleConnectToKnowledgeReturnType,
  'initialConnectedIds' | 'onConnectToKnowledgeOk'
>) {
  const { t } = useTranslation();
  const form = useForm<z.infer<typeof FormSchema>>({
    resolver: zodResolver(FormSchema),
    defaultValues: {
      knowledgeIds: initialConnectedIds,
    },
  });

  const options = useSelectKnowledgeOptions();

  function onSubmit(data: z.infer<typeof FormSchema>) {
    onConnectToKnowledgeOk(data.knowledgeIds);
  }

  //   useEffect(() => {
  //     form.setValue('knowledgeIds', initialConnectedIds); // this is invalid
  //   }, [form, initialConnectedIds]);

  return (
    <Form {...form}>
      <form
        onSubmit={form.handleSubmit(onSubmit)}
        className="space-y-6"
        id={FormId}
      >
        <FormField
          control={form.control}
          name="knowledgeIds"
          render={({ field }) => (
            <FormItem>
              <FormLabel>{t('common.name')}</FormLabel>
              <FormControl>
                <MultiSelect
                  options={options}
                  onValueChange={field.onChange}
                  defaultValue={field.value}
                  placeholder={t('fileManager.pleaseSelect')}
                  maxCount={100}
                  //   {...field}
                  modalPopover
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

export function LinkToDatasetDialog({
  hideModal,
  initialConnectedIds,
  onConnectToKnowledgeOk,
  loading,
}: IModalProps<any> &
  Pick<
    UseHandleConnectToKnowledgeReturnType,
    'initialConnectedIds' | 'onConnectToKnowledgeOk'
  >) {
  const { t } = useTranslation();
  return (
    <Dialog open onOpenChange={hideModal}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>{t('fileManager.addToKnowledge')}</DialogTitle>
        </DialogHeader>
        <LinkToDatasetForm
          initialConnectedIds={initialConnectedIds}
          onConnectToKnowledgeOk={onConnectToKnowledgeOk}
        ></LinkToDatasetForm>
        <DialogFooter>
          <ButtonLoading type="submit" form={FormId} loading={loading}>
            <div className="flex gap-2 items-center">
              <Link2 /> Save
            </div>
          </ButtonLoading>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/files/link-to-dataset-dialog.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (1): LinkToDatasetDialog
**Imports** (10): @/components/ui/button, @/components/ui/multi-select, @/hooks/knowledge-hooks, @/interfaces/common, @hookform/resolvers/zod, lucide-react, react-hook-form, react-i18next, zod, ./hooks

## Detailed Component Breakdown

### Component/Function: `FormId`

### Component/Function: `FormSchema`

### Component/Function: `LinkToDatasetForm`

### Component/Function: `LinkToDatasetDialog`


## Dependencies & Imports

- `./hooks`
- `@/components/ui/button`
- `@/components/ui/multi-select`
- `@/hooks/knowledge-hooks`
- `@/interfaces/common`
- `@hookform/resolvers/zod`
- `lucide-react`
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

- Potential test files: `web/src/pages/files/link-to-dataset-dialog.tsx`, `web/src/pages/files/link-to-dataset-dialog.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

19 keywords identified. See [link-to-dataset-dialog.tsx_kw.md](./link-to-dataset-dialog.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.652037*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
