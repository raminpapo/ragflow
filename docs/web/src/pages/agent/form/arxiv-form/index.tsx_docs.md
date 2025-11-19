# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/arxiv-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,675 bytes (2.61 KB)
- **Lines**: 97
- **Words**: 234
- **Characters**: 2,675
- **Last Modified**: 2025-11-19T02:13:24.591586
- **Extension**: `.tsx`

## Original Source

```tsx
import { FormContainer } from '@/components/form-container';
import { SelectWithSearch } from '@/components/originui/select-with-search';
import { TopNFormField } from '@/components/top-n-item';
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { useTranslate } from '@/hooks/common-hooks';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo, useMemo } from 'react';
import { useForm, useFormContext } from 'react-hook-form';
import { z } from 'zod';
import { initialArXivValues } from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { buildOutputList } from '../../utils/build-output-list';
import { FormWrapper } from '../components/form-wrapper';
import { Output } from '../components/output';
import { QueryVariable } from '../components/query-variable';

export const ArXivFormPartialSchema = {
  top_n: z.number(),
  sort_by: z.string(),
};

export const FormSchema = z.object({
  ...ArXivFormPartialSchema,
  query: z.string(),
});

export function ArXivFormWidgets() {
  const form = useFormContext();
  const { t } = useTranslate('flow');

  const options = useMemo(() => {
    return ['submittedDate', 'lastUpdatedDate', 'relevance'].map((x) => ({
      value: x,
      label: t(x),
    }));
  }, [t]);

  return (
    <>
      <TopNFormField></TopNFormField>
      <FormField
        control={form.control}
        name={`sort_by`}
        render={({ field }) => (
          <FormItem className="flex-1">
            <FormLabel>{t('sortBy')}</FormLabel>
            <FormControl>
              <SelectWithSearch {...field} options={options}></SelectWithSearch>
            </FormControl>
            <FormMessage />
          </FormItem>
        )}
      />
    </>
  );
}

const outputList = buildOutputList(initialArXivValues.outputs);

function ArXivForm({ node }: INextOperatorForm) {
  const defaultValues = useFormValues(initialArXivValues, node);

  const form = useForm<z.infer<typeof FormSchema>>({
    defaultValues,
    resolver: zodResolver(FormSchema),
  });

  useWatchFormChange(node?.id, form);

  return (
    <Form {...form}>
      <FormWrapper>
        <FormContainer>
          <QueryVariable></QueryVariable>
        </FormContainer>
        <FormContainer>
          <ArXivFormWidgets></ArXivFormWidgets>
        </FormContainer>
      </FormWrapper>
      <div className="p-5">
        <Output list={outputList}></Output>
      </div>
    </Form>
  );
}

export default memo(ArXivForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/arxiv-form/index.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (4): ArXivFormPartialSchema, FormSchema, ArXivFormWidgets, memo
**Imports** (16): @/components/form-container, @/components/originui/select-with-search, @/components/top-n-item, @/hooks/common-hooks, @hookform/resolvers/zod, react, react-hook-form, zod, ../../constant, ../../hooks/use-form-values, ../../hooks/use-watch-form-change, ../../interface, ../../utils/build-output-list, ../components/form-wrapper, ../components/output, ../components/query-variable

## Detailed Component Breakdown

### Component/Function: `ArXivFormPartialSchema`

### Component/Function: `FormSchema`

### Component/Function: `ArXivFormWidgets`

### Component/Function: `ArXivForm`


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
- `@/components/originui/select-with-search`
- `@/components/top-n-item`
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

- Potential test files: `web/src/pages/agent/form/arxiv-form/index.tsx`, `web/src/pages/agent/form/arxiv-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

18 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.924374*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
