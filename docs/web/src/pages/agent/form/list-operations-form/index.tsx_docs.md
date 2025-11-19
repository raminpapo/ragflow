# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/list-operations-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 4,606 bytes (4.50 KB)
- **Lines**: 141
- **Words**: 376
- **Characters**: 4,606
- **Last Modified**: 2025-11-19T02:13:24.622586
- **Extension**: `.tsx`

## Original Source

```tsx
import NumberInput from '@/components/originui/number-input';
import { SelectWithSearch } from '@/components/originui/select-with-search';
import { RAGFlowFormItem } from '@/components/ragflow-form';
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Separator } from '@/components/ui/separator';
import { useBuildSwitchOperatorOptions } from '@/hooks/logic-hooks/use-build-operator-options';
import { buildOptions } from '@/utils/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo } from 'react';
import { useForm, useWatch } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';
import {
  DataOperationsOperatorOptions,
  JsonSchemaDataType,
  ListOperations,
  SortMethod,
  initialListOperationsValues,
} from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { buildOutputList } from '../../utils/build-output-list';
import { FormWrapper } from '../components/form-wrapper';
import { Output, OutputSchema } from '../components/output';
import { PromptEditor } from '../components/prompt-editor';
import { QueryVariable } from '../components/query-variable';

export const RetrievalPartialSchema = {
  query: z.string(),
  operations: z.string(),
  n: z.number().int().min(0).optional(),
  sort_method: z.string().optional(),
  filter: z
    .object({
      value: z.string().optional(),
      operator: z.string().optional(),
    })
    .optional(),
  ...OutputSchema,
};

export const FormSchema = z.object(RetrievalPartialSchema);

export type ListOperationsFormSchemaType = z.infer<typeof FormSchema>;

const outputList = buildOutputList(initialListOperationsValues.outputs);

function ListOperationsForm({ node }: INextOperatorForm) {
  const { t } = useTranslation();

  const defaultValues = useFormValues(initialListOperationsValues, node);

  const form = useForm<ListOperationsFormSchemaType>({
    defaultValues: defaultValues,
    mode: 'onChange',
    resolver: zodResolver(FormSchema),
    shouldUnregister: true,
  });

  const operations = useWatch({ control: form.control, name: 'operations' });

  const ListOperationsOptions = buildOptions(
    ListOperations,
    t,
    `flow.ListOperationsOptions`,
    true,
  );
  const SortMethodOptions = buildOptions(
    SortMethod,
    t,
    `flow.SortMethodOptions`,
    true,
  );
  const operatorOptions = useBuildSwitchOperatorOptions(
    DataOperationsOperatorOptions,
  );
  useWatchFormChange(node?.id, form, true);

  return (
    <Form {...form}>
      <FormWrapper>
        <QueryVariable
          name="query"
          className="flex-1"
          types={[JsonSchemaDataType.Array]}
        ></QueryVariable>
        <Separator />
        <RAGFlowFormItem name="operations" label={t('flow.operations')}>
          <SelectWithSearch options={ListOperationsOptions} />
        </RAGFlowFormItem>
        {[
          ListOperations.TopN,
          ListOperations.Head,
          ListOperations.Tail,
        ].includes(operations as ListOperations) && (
          <FormField
            control={form.control}
            name="n"
            render={({ field }) => (
              <FormItem>
                <FormLabel>{t('flowNum')}</FormLabel>
                <FormControl>
                  <NumberInput {...field} className="w-full"></NumberInput>
                </FormControl>
                <FormMessage />
              </FormItem>
            )}
          />
        )}
        {[ListOperations.Sort].includes(operations as ListOperations) && (
          <RAGFlowFormItem name="sort_method" label={t('flow.sortMethod')}>
            <SelectWithSearch options={SortMethodOptions} />
          </RAGFlowFormItem>
        )}
        {[ListOperations.Filter].includes(operations as ListOperations) && (
          <div className="flex items-center gap-2">
            <RAGFlowFormItem name="filter.operator" className="flex-1">
              <SelectWithSearch options={operatorOptions}></SelectWithSearch>
            </RAGFlowFormItem>
            <Separator className="w-2" />
            <RAGFlowFormItem name="filter.value" className="flex-1">
              <PromptEditor showToolbar={false} multiLine={false} />
            </RAGFlowFormItem>
          </div>
        )}
        <Output list={outputList} isFormRequired></Output>
      </FormWrapper>
    </Form>
  );
}

export default memo(ListOperationsForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/list-operations-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (4): RetrievalPartialSchema, FormSchema, type, memo
**Imports** (19): @/components/originui/number-input, @/components/originui/select-with-search, @/components/ragflow-form, @/components/ui/separator, @/hooks/logic-hooks/use-build-operator-options, @/utils/form, @hookform/resolvers/zod, react, react-hook-form, react-i18next, zod, ../../hooks/use-form-values, ../../hooks/use-watch-form-change, ../../interface, ../../utils/build-output-list, ../components/form-wrapper, ../components/output, ../components/prompt-editor, ../components/query-variable

## Detailed Component Breakdown

### Component/Function: `RetrievalPartialSchema`

### Component/Function: `FormSchema`

### Component/Function: `ListOperationsForm`

### Component/Function: `ListOperationsOptions`

### Component/Function: `SortMethodOptions`


## Dependencies & Imports

- `../../hooks/use-form-values`
- `../../hooks/use-watch-form-change`
- `../../interface`
- `../../utils/build-output-list`
- `../components/form-wrapper`
- `../components/output`
- `../components/prompt-editor`
- `../components/query-variable`
- `@/components/originui/number-input`
- `@/components/originui/select-with-search`
- `@/components/ragflow-form`
- `@/components/ui/separator`
- `@/hooks/logic-hooks/use-build-operator-options`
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

- Potential test files: `web/src/pages/agent/form/list-operations-form/index.tsx`, `web/src/pages/agent/form/list-operations-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

28 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.199504*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
