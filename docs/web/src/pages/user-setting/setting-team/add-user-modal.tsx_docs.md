# File Documentation: add-user-modal.tsx

## File Metadata
- **Path**: `web/src/pages/user-setting/setting-team/add-user-modal.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,861 bytes (1.82 KB)
- **Lines**: 77
- **Words**: 169
- **Characters**: 1,861
- **Last Modified**: 2025-11-19T02:13:24.835589
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { Modal } from '@/components/ui/modal/modal';
import { IModalProps } from '@/interfaces/common';
import { zodResolver } from '@hookform/resolvers/zod';
import { useForm } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import * as z from 'zod';

const AddingUserModal = ({
  visible,
  hideModal,
  loading,
  onOk,
}: IModalProps<string>) => {
  const { t } = useTranslation();

  const formSchema = z.object({
    email: z
      .string()
      .email()
      .min(1, { message: t('common.required') }),
  });

  type FormData = z.infer<typeof formSchema>;

  const form = useForm<FormData>({
    resolver: zodResolver(formSchema),
    defaultValues: {
      email: '',
    },
  });

  const handleOk = async (data: FormData) => {
    return onOk?.(data.email);
  };

  return (
    <Modal
      title={t('setting.add')}
      open={visible || false}
      onOpenChange={(open) => !open && hideModal?.()}
      onOk={form.handleSubmit(handleOk)}
      confirmLoading={loading}
      okText={t('common.ok')}
      cancelText={t('common.cancel')}
    >
      <Form {...form}>
        <form onSubmit={form.handleSubmit(handleOk)} className="space-y-4">
          <FormField
            control={form.control}
            name="email"
            render={({ field }) => (
              <FormItem>
                <FormLabel required>{t('setting.email')}</FormLabel>
                <FormControl>
                  <Input placeholder={t('setting.email')} {...field} />
                </FormControl>
                <FormMessage />
              </FormItem>
            )}
          />
        </form>
      </Form>
    </Modal>
  );
};

export default AddingUserModal;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/user-setting/setting-team/add-user-modal.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): AddingUserModal
**Imports** (7): @/components/ui/input, @/components/ui/modal/modal, @/interfaces/common, @hookform/resolvers/zod, react-hook-form, react-i18next, zod

## Detailed Component Breakdown

### Component/Function: `AddingUserModal`


## Dependencies & Imports

- `@/components/ui/input`
- `@/components/ui/modal/modal`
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

- Potential test files: `web/src/pages/user-setting/setting-team/add-user-modal.tsx`, `web/src/pages/user-setting/setting-team/add-user-modal.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [add-user-modal.tsx_kw.md](./add-user-modal.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.275792*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
