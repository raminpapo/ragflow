# File Documentation: popover-form.tsx

## File Metadata
- **Path**: `web/src/pages/agent/debug-content/popover-form.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,647 bytes (2.58 KB)
- **Lines**: 104
- **Words**: 216
- **Characters**: 2,647
- **Last Modified**: 2025-11-19T02:13:24.582586
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormMessage,
} from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { Popover, PopoverContent } from '@/components/ui/popover';
import { useParseDocument } from '@/hooks/document-hooks';
import { IModalProps } from '@/interfaces/common';
import { zodResolver } from '@hookform/resolvers/zod';
import { PropsWithChildren } from 'react';
import { useForm } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';

const reg =
  /^(((ht|f)tps?):\/\/)?([^!@#$%^&*?.\s-]([^!@#$%^&*?.\s]{0,63}[^!@#$%^&*?.\s])?\.)+[a-z]{2,6}\/?/;

const FormSchema = z.object({
  url: z.string(),
  result: z.any(),
});

const values = {
  url: '',
  result: null,
};

export const PopoverForm = ({
  children,
  visible,
  switchVisible,
}: PropsWithChildren<IModalProps<any>>) => {
  const form = useForm({
    defaultValues: values,
    resolver: zodResolver(FormSchema),
  });
  const { parseDocument, loading } = useParseDocument();
  const { t } = useTranslation();

  // useResetFormOnCloseModal({
  //   form,
  //   visible,
  // });

  async function onSubmit(values: z.infer<typeof FormSchema>) {
    const val = values.url;

    if (reg.test(val)) {
      const ret = await parseDocument(val);
      if (ret?.data?.code === 0) {
        form.setValue('result', ret?.data?.data);
      }
    }
  }

  const content = (
    <Form {...form}>
      <form onSubmit={form.handleSubmit(onSubmit)}>
        <FormField
          control={form.control}
          name={`url`}
          render={({ field }) => (
            <FormItem className="flex-1">
              <FormControl>
                <Input
                  {...field}
                  // onPressEnter={(e) => e.preventDefault()}
                  placeholder={t('flow.pasteFileLink')}
                  // suffix={
                  //   <Button
                  //     type="primary"
                  //     onClick={onOk}
                  //     size={'small'}
                  //     loading={loading}
                  //   >
                  //     {t('common.submit')}
                  //   </Button>
                  // }
                />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />
        <FormField
          control={form.control}
          name={`result`}
          render={() => <></>}
        />
      </form>
    </Form>
  );

  return (
    <Popover open={visible} onOpenChange={switchVisible}>
      {children}
      <PopoverContent>{content}</PopoverContent>
    </Popover>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/debug-content/popover-form.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (1): PopoverForm
**Imports** (9): @/components/ui/input, @/components/ui/popover, @/hooks/document-hooks, @/interfaces/common, @hookform/resolvers/zod, react, react-hook-form, react-i18next, zod

## Detailed Component Breakdown

### Component/Function: `FormSchema`

### Component/Function: `PopoverForm`


## Dependencies & Imports

- `@/components/ui/input`
- `@/components/ui/popover`
- `@/hooks/document-hooks`
- `@/interfaces/common`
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

- Potential test files: `web/src/pages/agent/debug-content/popover-form.tsx`, `web/src/pages/agent/debug-content/popover-form.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [popover-form.tsx_kw.md](./popover-form.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.833082*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
