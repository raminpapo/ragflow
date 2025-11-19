# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/variable-assigner-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,746 bytes (1.71 KB)
- **Lines**: 53
- **Words**: 162
- **Characters**: 1,746
- **Last Modified**: 2025-11-19T02:13:24.654587
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/variable-assigner-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (4): VariableAssignerSchema, FormSchema, type, memo
**Imports** (11): @/components/ui/form, @hookform/resolvers/zod, react, react-hook-form, zod, ../../constant, ../../hooks/use-form-values, ../../hooks/use-watch-form-change, ../../interface, ../components/form-wrapper, ./dynamic-variables

## Detailed Component Breakdown

### Component/Function: `VariableAssignerSchema`

### Component/Function: `FormSchema`

### Component/Function: `VariableAssignerForm`


## Dependencies & Imports

- `../../constant`
- `../../hooks/use-form-values`
- `../../hooks/use-watch-form-change`
- `../../interface`
- `../components/form-wrapper`
- `./dynamic-variables`
- `@/components/ui/form`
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

- Potential test files: `web/src/pages/agent/form/variable-assigner-form/index.tsx`, `web/src/pages/agent/form/variable-assigner-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.454481*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
