# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/variable-assigner-form/index.tsx`  
**Lines**: 53  
**Size**: 1746 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Form } from '@/components/ui/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo } from 'react';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { initialDataOperationsValues } from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { FormWrapper } from '../components/form-wrapper';
import { DynamicVariables } from './dynamic-variables';

export const VariableAssignerSchema = {
  variables: z.array(
    z.object({
      variable: z.string().optional(),
      operator: z.string().optional(),
      parameter: z.string().or(z.number()).or(z.boolean()).optional(),
    }),
  ),
};

export const FormSchema = z.object(VariableAssignerSchema);

export type VariableAssignerFormSchemaType = z.infer<typeof FormSchema>;

// const outputList = buildOutputList(initialVariableAssignerValues.outputs);

function VariableAssignerForm({ node }: INextOperatorForm) {
  const defaultValues = useFormValues(initialDataOperationsValues, node);

  const form = useForm<VariableAssignerFormSchemaType>({
    defaultValues: defaultValues,
    mode: 'onChange',
    resolver: zodResolver(FormSchema),
  });

  useWatchFormChange(node?.id, form, true);

  return (
    <Form {...form}>
      <FormWrapper>
        <DynamicVariables name="variables" label="Variables"></DynamicVariables>
        {/* <Output list={outputList} isFormRequired></Output> */}
      </FormWrapper>
      {/* <DevTool control={form.control} placement="top-left" /> */}
      {/* set up the dev tool */}
    </Form>
  );
}

export default memo(VariableAssignerForm);

```

## Overview

**Imports** (11 total):
```typescript
import { Form } from '@/components/ui/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo } from 'react';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { initialDataOperationsValues } from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { FormWrapper } from '../components/form-wrapper';
import { DynamicVariables } from './dynamic-variables';
```

**Type Definitions** (1): VariableAssignerFormSchemaType

**Functions/Constants** (6): VariableAssignerSchema, FormSchema, outputList, VariableAssignerForm, defaultValues, form


## Detailed Component Walkthrough

### `VariableAssignerForm`
**Type**: Function/Component
**Parameters**: `{ node }: INextOperatorForm`


## Dependencies and Relationships

**External Dependencies** (5): @/components/ui/form, @hookform/resolvers/zod, react, react-hook-form, zod
**Relative Imports** (6): ../../constant, ../../hooks/use-form-values, ../../hooks/use-watch-form-change, ../../interface, ../components/form-wrapper, ./dynamic-variables

**Related Files in `web/src/pages/agent/form/variable-assigner-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`