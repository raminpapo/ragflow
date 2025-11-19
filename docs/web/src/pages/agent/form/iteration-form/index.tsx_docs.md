# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/iteration-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,758 bytes (1.72 KB)
- **Lines**: 58
- **Words**: 170
- **Characters**: 1,758
- **Last Modified**: 2025-11-19T02:13:24.618586
- **Extension**: `.tsx`

## Original Source

```tsx
import { FormContainer } from '@/components/form-container';
import { Form } from '@/components/ui/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo, useMemo } from 'react';
import { useForm, useWatch } from 'react-hook-form';
import { z } from 'zod';
import { JsonSchemaDataType } from '../../constant';
import { INextOperatorForm } from '../../interface';
import { FormWrapper } from '../components/form-wrapper';
import { Output } from '../components/output';
import { QueryVariable } from '../components/query-variable';
import { DynamicOutput } from './dynamic-output';
import { OutputArray } from './interface';
import { useValues } from './use-values';
import { useWatchFormChange } from './use-watch-form-change';

const FormSchema = z.object({
  query: z.string().optional(),
  outputs: z.array(z.object({ name: z.string(), value: z.any() })).optional(),
});

function IterationForm({ node }: INextOperatorForm) {
  const defaultValues = useValues(node);

  const form = useForm({
    defaultValues: defaultValues,
    resolver: zodResolver(FormSchema),
  });

  const outputs: OutputArray = useWatch({
    control: form?.control,
    name: 'outputs',
  });

  const outputList = useMemo(() => {
    return outputs.map((x) => ({ title: x.name, type: x?.type }));
  }, [outputs]);

  useWatchFormChange(node?.id, form);

  return (
    <Form {...form}>
      <FormWrapper>
        <FormContainer>
          <QueryVariable
            name="items_ref"
            types={[JsonSchemaDataType.Array]}
          ></QueryVariable>
        </FormContainer>
        <DynamicOutput node={node}></DynamicOutput>
        <Output list={outputList}></Output>
      </FormWrapper>
    </Form>
  );
}

export default memo(IterationForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/iteration-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (15): @/components/form-container, @/components/ui/form, @hookform/resolvers/zod, react, react-hook-form, zod, ../../constant, ../../interface, ../components/form-wrapper, ../components/output, ../components/query-variable, ./dynamic-output, ./interface, ./use-values, ./use-watch-form-change

## Detailed Component Breakdown

### Component/Function: `FormSchema`

### Component/Function: `IterationForm`


## Dependencies & Imports

- `../../constant`
- `../../interface`
- `../components/form-wrapper`
- `../components/output`
- `../components/query-variable`
- `./dynamic-output`
- `./interface`
- `./use-values`
- `./use-watch-form-change`
- `@/components/form-container`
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

- Potential test files: `web/src/pages/agent/form/iteration-form/index.tsx`, `web/src/pages/agent/form/iteration-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.173261*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
