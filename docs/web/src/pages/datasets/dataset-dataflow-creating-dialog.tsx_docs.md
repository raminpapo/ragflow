# File Documentation: dataset-dataflow-creating-dialog.tsx

## File Metadata
- **Path**: `web/src/pages/datasets/dataset-dataflow-creating-dialog.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,001 bytes (2.93 KB)
- **Lines**: 124
- **Words**: 241
- **Characters**: 3,001
- **Last Modified**: 2025-11-19T02:13:24.754588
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
import { Input } from '@/components/ui/input';
import { IModalProps } from '@/interfaces/common';
import { zodResolver } from '@hookform/resolvers/zod';
import { useForm, useWatch } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';
import {
  DataExtractKnowledgeItem,
  DataFlowItem,
  EmbeddingModelItem,
  ParseTypeItem,
  TeamItem,
} from '../dataset/dataset-setting/configuration/common-item';

const FormId = 'dataset-creating-form';

export function InputForm({ onOk }: IModalProps<any>) {
  const { t } = useTranslation();

  const FormSchema = z.object({
    name: z
      .string()
      .min(1, {
        message: t('knowledgeList.namePlaceholder'),
      })
      .trim(),
    parseType: z.number().optional(),
  });

  const form = useForm<z.infer<typeof FormSchema>>({
    resolver: zodResolver(FormSchema),
    defaultValues: {
      name: '',
      parseType: 1,
    },
  });

  function onSubmit(data: z.infer<typeof FormSchema>) {
    onOk?.(data.name);
  }
  const parseType = useWatch({
    control: form.control,
    name: 'parseType',
  });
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
              <FormLabel>
                <span className="text-destructive mr-1"> *</span>
                {t('knowledgeList.name')}
              </FormLabel>
              <FormControl>
                <Input
                  placeholder={t('knowledgeList.namePlaceholder')}
                  {...field}
                />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />
        <EmbeddingModelItem line={2} />
        <ParseTypeItem />
        {parseType === 2 && (
          <>
            <DataFlowItem />
            <DataExtractKnowledgeItem />
            <TeamItem />
          </>
        )}
      </form>
    </Form>
  );
}

export function DatasetCreatingDialog({
  hideModal,
  onOk,
  loading,
}: IModalProps<any>) {
  const { t } = useTranslation();

  return (
    <Dialog open onOpenChange={hideModal}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>{t('knowledgeList.createKnowledgeBase')}</DialogTitle>
        </DialogHeader>
        <InputForm onOk={onOk}></InputForm>
        <DialogFooter>
          <ButtonLoading type="submit" form={FormId} loading={loading}>
            {t('common.save')}
          </ButtonLoading>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/datasets/dataset-dataflow-creating-dialog.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (2): InputForm, DatasetCreatingDialog
**Imports** (7): @/components/ui/button, @/components/ui/input, @/interfaces/common, @hookform/resolvers/zod, react-hook-form, react-i18next, zod

## Detailed Component Breakdown

### Component/Function: `FormId`

### Component/Function: `InputForm`

### Component/Function: `FormSchema`

### Component/Function: `DatasetCreatingDialog`


## Dependencies & Imports

- `@/components/ui/button`
- `@/components/ui/input`
- `@/interfaces/common`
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

- Potential test files: `web/src/pages/datasets/dataset-dataflow-creating-dialog.tsx`, `web/src/pages/datasets/dataset-dataflow-creating-dialog.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

22 keywords identified. See [dataset-dataflow-creating-dialog.tsx_kw.md](./dataset-dataflow-creating-dialog.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.528157*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
