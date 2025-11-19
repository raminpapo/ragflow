# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/tokenizer-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,877 bytes (2.81 KB)
- **Lines**: 92
- **Words**: 248
- **Characters**: 2,877
- **Last Modified**: 2025-11-19T02:13:24.636586
- **Extension**: `.tsx`

## Original Source

```tsx
import { SelectWithSearch } from '@/components/originui/select-with-search';
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { SliderInputFormField } from '@/components/slider-input-form-field';
import { Form } from '@/components/ui/form';
import { MultiSelect } from '@/components/ui/multi-select';
import { buildOptions } from '@/utils/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo } from 'react';
import { useForm } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';
import {
  initialTokenizerValues,
  TokenizerFields,
  TokenizerSearchMethod,
} from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { buildOutputList } from '../../utils/build-output-list';
import { FormWrapper } from '../components/form-wrapper';
import { Output } from '../components/output';

const outputList = buildOutputList(initialTokenizerValues.outputs);

export const FormSchema = z.object({
  search_method: z.array(z.string()).min(1),
  filename_embd_weight: z.number(),
  fields: z.string(),
});

export type TokenizerFormSchemaType = z.infer<typeof FormSchema>;

const TokenizerForm = ({ node }: INextOperatorForm) => {
  const { t } = useTranslation();
  const defaultValues = useFormValues(initialTokenizerValues, node);

  const SearchMethodOptions = buildOptions(
    TokenizerSearchMethod,
    t,
    `flow.tokenizerSearchMethodOptions`,
  );
  const FieldsOptions = buildOptions(
    TokenizerFields,
    t,
    'flow.tokenizerFieldsOptions',
  );

  const form = useForm<TokenizerFormSchemaType>({
    defaultValues,
    resolver: zodResolver(FormSchema),
    mode: 'onChange',
  });

  useWatchFormChange(node?.id, form);

  return (
    <Form {...form}>
      <FormWrapper>
        <RAGFlowFormItem
          name="search_method"
          label={t('flow.searchMethod')}
          tooltip={t('flow.searchMethodTip')}
        >
          {(field) => (
            <MultiSelect
              options={SearchMethodOptions}
              onValueChange={field.onChange}
              defaultValue={field.value}
              variant="inverted"
            />
          )}
        </RAGFlowFormItem>
        <SliderInputFormField
          name="filename_embd_weight"
          label={t('flow.filenameEmbeddingWeight')}
          max={0.5}
          step={0.01}
        ></SliderInputFormField>
        <RAGFlowFormItem name="fields" label={t('flow.fields')}>
          {(field) => <SelectWithSearch options={FieldsOptions} {...field} />}
        </RAGFlowFormItem>
      </FormWrapper>
      <div className="p-5">
        <Output list={outputList}></Output>
      </div>
    </Form>
  );
};

export default memo(TokenizerForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/tokenizer-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (3): FormSchema, type, memo
**Imports** (17): @/components/originui/select-with-search, @/components/ragflow-form, @/components/slider-input-form-field, @/components/ui/form, @/components/ui/multi-select, @/utils/form, @hookform/resolvers/zod, react, react-hook-form, react-i18next, zod, ../../hooks/use-form-values, ../../hooks/use-watch-form-change, ../../interface, ../../utils/build-output-list, ../components/form-wrapper, ../components/output

## Detailed Component Breakdown

### Component/Function: `FormSchema`

### Component/Function: `TokenizerForm`

### Component/Function: `SearchMethodOptions`

### Component/Function: `FieldsOptions`


## Dependencies & Imports

- `../../hooks/use-form-values`
- `../../hooks/use-watch-form-change`
- `../../interface`
- `../../utils/build-output-list`
- `../components/form-wrapper`
- `../components/output`
- `@/components/originui/select-with-search`
- `@/components/ragflow-form`
- `@/components/slider-input-form-field`
- `@/components/ui/form`
- `@/components/ui/multi-select`
- `@/utils/form`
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

- Potential test files: `web/src/pages/agent/form/tokenizer-form/index.tsx`, `web/src/pages/agent/form/tokenizer-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

16 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.318868*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
