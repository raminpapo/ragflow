# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/variable-aggregator-form/index.tsx`  
**Lines**: 70  
**Size**: 2337 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (17 total):
```typescript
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
... and 2 more imports
```

**Functions/Constants** (6): VariableAggregatorForm, getNode, defaultValues, form, appendItem, outputList


## Detailed Component Walkthrough

### `VariableAggregatorForm`
**Type**: Function/Component
**Parameters**: `{ node }: INextOperatorForm`


## Dependencies and Relationships

**External Dependencies** (7): @/components/ui/button, @/components/ui/form, @/components/ui/separator, @hookform/resolvers/zod, react, react-hook-form, react-i18next
**Relative Imports** (10): ../../constant, ../../hooks/use-form-values, ../../interface, ../../store, ../../utils/build-output-list, ../components/form-wrapper, ../components/output, ./dynamic-group-variable, ./schema, ./use-watch-change

**Related Files in `web/src/pages/agent/form/variable-aggregator-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`