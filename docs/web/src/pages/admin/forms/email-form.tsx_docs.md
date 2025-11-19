# File Documentation: email-form.tsx

## File Metadata
- **Path**: `web/src/pages/admin/forms/email-form.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,360 bytes (2.30 KB)
- **Lines**: 103
- **Words**: 201
- **Characters**: 2,360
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

interface CreateEmailFormData {
  email: string;
}

interface CreateEmailFormProps {
  id: string;
  form: ReturnType<typeof useForm<CreateEmailFormData>>;
  onSubmit?: (data: CreateEmailFormData) => void;
}

export const CreateEmailForm = ({
  id,
  form,
  onSubmit = () => {},
}: CreateEmailFormProps) => {
  const { t } = useTranslation();

  return (
    <Form {...form}>
      <form
        id={id}
        onSubmit={form.handleSubmit(onSubmit)}
        className="space-y-6"
      >
        {/* Email field */}
        <FormField
          control={form.control}
          name="email"
          render={({ field }) => (
            <FormItem>
              <FormLabel className="text-sm font-medium">
                {t('admin.email')}
              </FormLabel>
              <FormControl>
                <Input
                  placeholder="name@example.com"
                  autoComplete="email"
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
function useCreateEmailForm(props?: {
  defaultValues: Partial<CreateEmailFormData>;
}) {
  const { t } = useTranslation();
  const id = useId();

  const schema = useMemo(() => {
    return z.object({
      email: z.string().email({ message: t('admin.invalidEmail') }),
    });
  }, [t]);

  const form = useForm<CreateEmailFormData>({
    defaultValues: {
      email: '',
      ...(props?.defaultValues ?? {}),
    },
    resolver: zodResolver(schema),
  });

  const FormComponent = useCallback(
    (props: Partial<CreateEmailFormProps>) => (
      <CreateEmailForm id={id} form={form} {...props} />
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

export default useCreateEmailForm;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/admin/forms/email-form.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): CreateEmailForm, useCreateEmailForm
**Imports** (6): @/components/ui/input, @hookform/resolvers/zod, react, react-hook-form, react-i18next, zod

## Detailed Component Breakdown

### Component/Function: `CreateEmailForm`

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

No specific performance or security concerns detected in automated analysis.

## Related Files

- Potential test files: `web/src/pages/admin/forms/email-form.tsx`, `web/src/pages/admin/forms/email-form.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

14 keywords identified. See [email-form.tsx_kw.md](./email-form.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.539168*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
