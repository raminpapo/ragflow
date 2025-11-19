# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/github-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,629 bytes (1.59 KB)
- **Lines**: 53
- **Words**: 155
- **Characters**: 1,629
- **Last Modified**: 2025-11-19T02:13:24.613586
- **Extension**: `.tsx`

## Original Source

```tsx
import { FormContainer } from '@/components/form-container';
import { TopNFormField } from '@/components/top-n-item';
import { Form } from '@/components/ui/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo } from 'react';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { initialGithubValues } from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { buildOutputList } from '../../utils/build-output-list';
import { FormWrapper } from '../components/form-wrapper';
import { Output } from '../components/output';
import { QueryVariable } from '../components/query-variable';

export const FormSchema = z.object({
  query: z.string(),
  top_n: z.number(),
});

const outputList = buildOutputList(initialGithubValues.outputs);

function GithubForm({ node }: INextOperatorForm) {
  const defaultValues = useFormValues(initialGithubValues, node);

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
          <TopNFormField></TopNFormField>
        </FormContainer>
      </FormWrapper>
      <div className="p-5">
        <Output list={outputList}></Output>
      </div>
    </Form>
  );
}

export default memo(GithubForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/github-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): FormSchema, memo
**Imports** (15): @/components/form-container, @/components/top-n-item, @/components/ui/form, @hookform/resolvers/zod, react, react-hook-form, zod, ../../constant, ../../hooks/use-form-values, ../../hooks/use-watch-form-change, ../../interface, ../../utils/build-output-list, ../components/form-wrapper, ../components/output, ../components/query-variable

## Detailed Component Breakdown

### Component/Function: `FormSchema`

### Component/Function: `GithubForm`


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

- Potential test files: `web/src/pages/agent/form/github-form/index.tsx`, `web/src/pages/agent/form/github-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.125833*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
