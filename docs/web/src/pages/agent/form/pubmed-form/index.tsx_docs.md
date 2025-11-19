# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/pubmed-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,463 bytes (2.41 KB)
- **Lines**: 91
- **Words**: 216
- **Characters**: 2,463
- **Last Modified**: 2025-11-19T02:13:24.627586
- **Extension**: `.tsx`

## Original Source

```tsx
import { FormContainer } from '@/components/form-container';
import { TopNFormField } from '@/components/top-n-item';
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { useTranslate } from '@/hooks/common-hooks';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo } from 'react';
import { useForm, useFormContext } from 'react-hook-form';
import { z } from 'zod';
import { initialPubMedValues } from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { buildOutputList } from '../../utils/build-output-list';
import { FormWrapper } from '../components/form-wrapper';
import { Output } from '../components/output';
import { QueryVariable } from '../components/query-variable';

export const PubMedFormPartialSchema = {
  top_n: z.number(),
  email: z.string().email(),
};

export const FormSchema = z.object({
  ...PubMedFormPartialSchema,
  query: z.string(),
});

export function PubMedFormWidgets() {
  const form = useFormContext();
  const { t } = useTranslate('flow');

  return (
    <>
      <TopNFormField></TopNFormField>
      <FormField
        control={form.control}
        name="email"
        render={({ field }) => (
          <FormItem>
            <FormLabel tooltip={t('emailTip')}>{t('email')}</FormLabel>
            <FormControl>
              <Input {...field} />
            </FormControl>
            <FormMessage />
          </FormItem>
        )}
      />
    </>
  );
}

const outputList = buildOutputList(initialPubMedValues.outputs);

function PubMedForm({ node }: INextOperatorForm) {
  const defaultValues = useFormValues(initialPubMedValues, node);

  const form = useForm<z.infer<typeof FormSchema>>({
    defaultValues,
    resolver: zodResolver(FormSchema),
    mode: 'onChange',
  });

  useWatchFormChange(node?.id, form);

  return (
    <Form {...form}>
      <FormWrapper>
        <FormContainer>
          <QueryVariable></QueryVariable>
        </FormContainer>
        <FormContainer>
          <PubMedFormWidgets></PubMedFormWidgets>
        </FormContainer>
      </FormWrapper>
      <div className="p-5">
        <Output list={outputList}></Output>
      </div>
    </Form>
  );
}

export default memo(PubMedForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/pubmed-form/index.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (4): PubMedFormPartialSchema, FormSchema, PubMedFormWidgets, memo
**Imports** (16): @/components/form-container, @/components/top-n-item, @/components/ui/input, @/hooks/common-hooks, @hookform/resolvers/zod, react, react-hook-form, zod, ../../constant, ../../hooks/use-form-values, ../../hooks/use-watch-form-change, ../../interface, ../../utils/build-output-list, ../components/form-wrapper, ../components/output, ../components/query-variable

## Detailed Component Breakdown

### Component/Function: `PubMedFormPartialSchema`

### Component/Function: `FormSchema`

### Component/Function: `PubMedFormWidgets`

### Component/Function: `PubMedForm`


## Dependencies & Imports

- `../../constant`
- `../../hooks/use-form-values`
- `../../hooks/use-watch-form-change`
- `../../interface`
- `../../utils/build-output-list`
- `../components/form-wrapper`
- `../components/output`
- `../components/query-variable`
- `@/components/form-container`
- `@/components/top-n-item`
- `@/components/ui/input`
- `@/hooks/common-hooks`
- `@hookform/resolvers/zod`
- `react-hook-form`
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

- Potential test files: `web/src/pages/agent/form/pubmed-form/index.tsx`, `web/src/pages/agent/form/pubmed-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

16 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.242120*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
