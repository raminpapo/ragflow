# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/variable-aggregator-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,337 bytes (2.28 KB)
- **Lines**: 70
- **Words**: 204
- **Characters**: 2,337
- **Last Modified**: 2025-11-19T02:13:24.652586
- **Extension**: `.tsx`

## Original Source

```tsx
import { BlockButton } from '@/components/ui/button';
import { Form } from '@/components/ui/form';
import { Separator } from '@/components/ui/separator';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo, useCallback } from 'react';
import { useFieldArray, useForm } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { initialDataOperationsValues } from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { INextOperatorForm } from '../../interface';
import useGraphStore from '../../store';
import { buildOutputList } from '../../utils/build-output-list';
import { FormWrapper } from '../components/form-wrapper';
import { Output } from '../components/output';
import { DynamicGroupVariable } from './dynamic-group-variable';
import { FormSchema, VariableAggregatorFormSchemaType } from './schema';
import { useWatchFormChange } from './use-watch-change';

function VariableAggregatorForm({ node }: INextOperatorForm) {
  const { t } = useTranslation();
  const getNode = useGraphStore((state) => state.getNode);

  const defaultValues = useFormValues(initialDataOperationsValues, node);

  const form = useForm<VariableAggregatorFormSchemaType>({
    defaultValues: defaultValues,
    mode: 'onChange',
    resolver: zodResolver(FormSchema),
    shouldUnregister: true,
  });

  const { fields, remove, append } = useFieldArray({
    name: 'groups',
    control: form.control,
  });

  const appendItem = useCallback(() => {
    append({ group_name: `Group${fields.length}`, variables: [] });
  }, [append, fields.length]);

  const outputList = buildOutputList(
    getNode(node?.id)?.data.form.outputs ?? {},
  );

  useWatchFormChange(node?.id, form);

  return (
    <Form {...form}>
      <FormWrapper>
        <section className="divide-y">
          {fields.map((field, idx) => (
            <DynamicGroupVariable
              key={field.id}
              name={`groups.${idx}`}
              parentIndex={idx}
              removeParent={remove}
            ></DynamicGroupVariable>
          ))}
        </section>
        <BlockButton onClick={appendItem}>{t('common.add')}</BlockButton>
        <Separator />

        <Output list={outputList}></Output>
      </FormWrapper>
    </Form>
  );
}

export default memo(VariableAggregatorForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/variable-aggregator-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (17): @/components/ui/button, @/components/ui/form, @/components/ui/separator, @hookform/resolvers/zod, react, react-hook-form, react-i18next, ../../constant, ../../hooks/use-form-values, ../../interface, ../../store, ../../utils/build-output-list, ../components/form-wrapper, ../components/output, ./dynamic-group-variable, ./schema, ./use-watch-change

## Detailed Component Breakdown

### Component/Function: `VariableAggregatorForm`


## Dependencies & Imports

- `../../constant`
- `../../hooks/use-form-values`
- `../../interface`
- `../../store`
- `../../utils/build-output-list`
- `../components/form-wrapper`
- `../components/output`
- `./dynamic-group-variable`
- `./schema`
- `./use-watch-change`
- `@/components/ui/button`
- `@/components/ui/form`
- `@/components/ui/separator`
- `@hookform/resolvers/zod`
- `react-hook-form`
- `react-i18next`
- `react`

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

- Potential test files: `web/src/pages/agent/form/variable-aggregator-form/index.tsx`, `web/src/pages/agent/form/variable-aggregator-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.430548*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
