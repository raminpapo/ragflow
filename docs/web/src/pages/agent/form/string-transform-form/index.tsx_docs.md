# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/string-transform-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 5,186 bytes (5.06 KB)
- **Lines**: 167
- **Words**: 373
- **Characters**: 5,186
- **Last Modified**: 2025-11-19T02:13:24.632586
- **Extension**: `.tsx`

## Original Source

```tsx
import { FormContainer } from '@/components/form-container';
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { MultiSelect } from '@/components/ui/multi-select';
import { RAGFlowSelect } from '@/components/ui/select';
import { zodResolver } from '@hookform/resolvers/zod';
import { t } from 'i18next';
import { toLower } from 'lodash';
import { memo, useCallback, useMemo } from 'react';
import { useForm, useWatch } from 'react-hook-form';
import { z } from 'zod';
import {
  StringTransformDelimiter,
  StringTransformMethod,
  initialStringTransformValues,
} from '../../constant';
import { INextOperatorForm } from '../../interface';
import { FormWrapper } from '../components/form-wrapper';
import { Output, transferOutputs } from '../components/output';
import { PromptEditor } from '../components/prompt-editor';
import { QueryVariable } from '../components/query-variable';
import { useValues } from './use-values';
import { useWatchFormChange } from './use-watch-form-change';

const DelimiterOptions = Object.entries(StringTransformDelimiter).map(
  ([key, val]) => ({ label: t('flow.' + toLower(key)), value: val }),
);

function StringTransformForm({ node }: INextOperatorForm) {
  const values = useValues(node);

  const FormSchema = z.object({
    method: z.string(),
    split_ref: z.string().optional(),
    script: z.string().optional(),
    delimiters: z.array(z.string()).or(z.string()),
    outputs: z.object({ result: z.object({ type: z.string() }) }).optional(),
  });

  const form = useForm<z.infer<typeof FormSchema>>({
    defaultValues: values,
    resolver: zodResolver(FormSchema),
  });

  const method = useWatch({ control: form.control, name: 'method' });

  const isSplit = method === StringTransformMethod.Split;

  const outputList = useMemo(() => {
    return transferOutputs(values.outputs);
  }, [values.outputs]);

  const handleMethodChange = useCallback(
    (value: StringTransformMethod) => {
      const isMerge = value === StringTransformMethod.Merge;
      const outputs = {
        ...initialStringTransformValues.outputs,
        result: {
          type: isMerge ? 'string' : 'Array<string>',
        },
      };
      form.setValue('outputs', outputs);
      form.setValue(
        'delimiters',
        isMerge ? StringTransformDelimiter.Comma : [],
      );
    },
    [form],
  );

  useWatchFormChange(node?.id, form);

  return (
    <Form {...form}>
      <FormWrapper>
        <FormContainer>
          <FormField
            control={form.control}
            name="method"
            render={({ field }) => (
              <FormItem>
                <FormLabel>{t('flow.method')}</FormLabel>
                <FormControl>
                  <RAGFlowSelect
                    {...field}
                    options={Object.values(StringTransformMethod).map(
                      (val) => ({ label: t('flow.' + val), value: val }),
                    )}
                    onChange={(value) => {
                      handleMethodChange(value);
                      field.onChange(value);
                    }}
                  ></RAGFlowSelect>
                </FormControl>
                <FormMessage />
              </FormItem>
            )}
          />
          {isSplit && (
            <QueryVariable
              label={<FormLabel>split_ref</FormLabel>}
              name="split_ref"
            ></QueryVariable>
          )}
          {isSplit || (
            <FormField
              control={form.control}
              name="script"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>{t('flow.script')}</FormLabel>
                  <FormControl>
                    <PromptEditor {...field} showToolbar={false}></PromptEditor>
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />
          )}
          <FormField
            control={form.control}
            name="delimiters"
            render={({ field }) => (
              <FormItem>
                <FormLabel>{t('flow.delimiters')}</FormLabel>
                <FormControl>
                  {isSplit ? (
                    <MultiSelect
                      options={DelimiterOptions}
                      onValueChange={field.onChange}
                      defaultValue={field.value as string[]}
                      variant="inverted"
                      // {...field}
                    />
                  ) : (
                    <RAGFlowSelect
                      {...field}
                      options={DelimiterOptions}
                    ></RAGFlowSelect>
                  )}
                </FormControl>
                <FormMessage />
              </FormItem>
            )}
          />
          <FormField
            control={form.control}
            name="outputs"
            render={() => <div></div>}
          />
        </FormContainer>
      </FormWrapper>
      <div className="p-5">
        <Output list={outputList}></Output>
      </div>
    </Form>
  );
}

export default memo(StringTransformForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/string-transform-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (16): @/components/form-container, @/components/ui/multi-select, @/components/ui/select, @hookform/resolvers/zod, i18next, lodash, react, react-hook-form, zod, ../../interface, ../components/form-wrapper, ../components/output, ../components/prompt-editor, ../components/query-variable, ./use-values, ./use-watch-form-change

## Detailed Component Breakdown

### Component/Function: `DelimiterOptions`

### Component/Function: `StringTransformForm`

### Component/Function: `FormSchema`


## Dependencies & Imports

- `../../interface`
- `../components/form-wrapper`
- `../components/output`
- `../components/prompt-editor`
- `../components/query-variable`
- `./use-values`
- `./use-watch-form-change`
- `@/components/form-container`
- `@/components/ui/multi-select`
- `@/components/ui/select`
- `@hookform/resolvers/zod`
- `i18next`
- `lodash`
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

- Potential test files: `web/src/pages/agent/form/string-transform-form/index.tsx`, `web/src/pages/agent/form/string-transform-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

24 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.277597*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
