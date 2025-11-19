# File Documentation: change-password-form.tsx

## File Metadata
- **Path**: `web/src/pages/admin/forms/change-password-form.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,852 bytes (3.76 KB)
- **Lines**: 151
- **Words**: 309
- **Characters**: 3,852
- **Last Modified**: 2025-11-19T02:13:24.554585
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
import { zodResolver } from '@hookform/resolvers/zod';
import { useCallback, useId, useMemo } from 'react';
import { useForm } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';

interface ChangePasswordFormData {
  newPassword: string;
  confirmPassword: string;
}

interface ChangePasswordFormProps {
  id: string;
  form: ReturnType<typeof useForm<ChangePasswordFormData>>;
  email?: string;
  onSubmit?: (data: ChangePasswordFormData) => void;
}

export const ChangePasswordForm = ({
  id,
  form,
  email,
  onSubmit = () => {},
}: ChangePasswordFormProps) => {
  const { t } = useTranslation();

  return (
    <Form {...form}>
      <form
        id={id}
        onSubmit={form.handleSubmit(onSubmit)}
        className="space-y-6"
      >
        {/* Email field (readonly) */}
        <div>
          <FormLabel className="text-sm font-medium">
            {t('admin.email')}
          </FormLabel>
          <Input
            value={email}
            readOnly
            className="mt-2 px-3 h-10 bg-bg-input border-border-button"
          />
        </div>

        {/* New password field */}
        <FormField
          control={form.control}
          name="newPassword"
          render={({ field }) => (
            <FormItem>
              <FormLabel className="text-sm font-medium">
                {t('admin.newPassword')}
              </FormLabel>

              <FormControl>
                <Input
                  type="password"
                  placeholder={t('admin.newPassword')}
                  autoComplete="new-password"
                  className="mt-2 px-3 h-10 bg-bg-input border-border-button"
                  {...field}
                />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />

        {/* Confirm password field */}
        <FormField
          control={form.control}
          name="confirmPassword"
          render={({ field }) => (
            <FormItem>
              <FormLabel className="text-sm font-medium">
                {t('admin.confirmNewPassword')}
              </FormLabel>
              <FormControl>
                <Input
                  type="password"
                  placeholder={t('admin.confirmNewPassword')}
                  autoComplete="new-password"
                  className="mt-2 px-3 h-10 bg-bg-input border-border-button"
                  {...field}
                />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />
      </form>
    </Form>
  );
};

// Export the form validation state for parent component
function useChangePasswordForm() {
  const { t } = useTranslation();
  const id = useId();

  const schema = useMemo(() => {
    return z
      .object({
        newPassword: z
          .string()
          .min(8, { message: t('admin.passwordMinLength') }),
        confirmPassword: z
          .string()
          .min(8, { message: t('admin.confirmPasswordRequired') }),
      })
      .refine((data) => data.newPassword === data.confirmPassword, {
        message: t('admin.confirmPasswordDoNotMatch'),
        path: ['confirmPassword'],
      });
  }, [t]);

  const form = useForm<ChangePasswordFormData>({
    defaultValues: {
      newPassword: '',
      confirmPassword: '',
    },
    resolver: zodResolver(schema),
  });

  const FormComponent = useCallback(
    (props: Partial<ChangePasswordFormProps>) => (
      <ChangePasswordForm id={id} form={form} {...props} />
    ),
    [id, form],
  );

  return {
    schema,
    id,
    form,
    FormComponent,
  };
}

export default useChangePasswordForm;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/admin/forms/change-password-form.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): ChangePasswordForm, useChangePasswordForm
**Imports** (6): @/components/ui/input, @hookform/resolvers/zod, react, react-hook-form, react-i18next, zod

## Detailed Component Breakdown

### Component/Function: `ChangePasswordForm`

### Component/Function: `FormComponent`


## Dependencies & Imports

- `@/components/ui/input`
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

⚠️ **Security**: This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper handling.

## Related Files

- Potential test files: `web/src/pages/admin/forms/change-password-form.tsx`, `web/src/pages/admin/forms/change-password-form.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

14 keywords identified. See [change-password-form.tsx_kw.md](./change-password-form.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.535362*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
