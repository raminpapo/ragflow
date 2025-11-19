# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/duckduckgo-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,571 bytes (2.51 KB)
- **Lines**: 92
- **Words**: 229
- **Characters**: 2,571
- **Last Modified**: 2025-11-19T02:13:24.610586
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
import { RAGFlowSelect } from '@/components/ui/select';
import { useTranslate } from '@/hooks/common-hooks';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo, useMemo } from 'react';
import { useForm, useFormContext } from 'react-hook-form';
import { z } from 'zod';
import { Channel, initialDuckValues } from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { buildOutputList } from '../../utils/build-output-list';
import { FormWrapper } from '../components/form-wrapper';
import { Output } from '../components/output';
import { QueryVariable } from '../components/query-variable';

export const DuckDuckGoFormPartialSchema = {
  top_n: z.string(),
  channel: z.string(),
};

const FormSchema = z.object({
  query: z.string(),
  ...DuckDuckGoFormPartialSchema,
});

export function DuckDuckGoWidgets() {
  const { t } = useTranslate('flow');
  const form = useFormContext();

  const options = useMemo(() => {
    return Object.values(Channel).map((x) => ({ value: x, label: t(x) }));
  }, [t]);

  return (
    <>
      <TopNFormField></TopNFormField>
      <FormField
        control={form.control}
        name={'channel'}
        render={({ field }) => (
          <FormItem>
            <FormLabel tooltip={t('channelTip')}>{t('channel')}</FormLabel>
            <FormControl>
              <RAGFlowSelect {...field} options={options} />
            </FormControl>
            <FormMessage />
          </FormItem>
        )}
      />
    </>
  );
}

const outputList = buildOutputList(initialDuckValues.outputs);

function DuckDuckGoForm({ node }: INextOperatorForm) {
  const defaultValues = useFormValues(initialDuckValues, node);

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
          <DuckDuckGoWidgets></DuckDuckGoWidgets>
        </FormContainer>
      </FormWrapper>
      <div className="p-5">
        <Output list={outputList}></Output>
      </div>
    </Form>
  );
}

export default memo(DuckDuckGoForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/duckduckgo-form/index.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (3): DuckDuckGoFormPartialSchema, DuckDuckGoWidgets, memo
**Imports** (16): @/components/form-container, @/components/top-n-item, @/components/ui/select, @/hooks/common-hooks, @hookform/resolvers/zod, react, react-hook-form, zod, ../../constant, ../../hooks/use-form-values, ../../hooks/use-watch-form-change, ../../interface, ../../utils/build-output-list, ../components/form-wrapper, ../components/output, ../components/query-variable

## Detailed Component Breakdown

### Component/Function: `DuckDuckGoFormPartialSchema`

### Component/Function: `FormSchema`

### Component/Function: `DuckDuckGoWidgets`

### Component/Function: `DuckDuckGoForm`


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
- `@/components/ui/select`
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

- Potential test files: `web/src/pages/agent/form/duckduckgo-form/index.tsx`, `web/src/pages/agent/form/duckduckgo-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

17 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.102300*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
