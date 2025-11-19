# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/tavily-extract-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,689 bytes (3.60 KB)
- **Lines**: 122
- **Words**: 265
- **Characters**: 3,689
- **Last Modified**: 2025-11-19T02:13:24.634586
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
import { RAGFlowSelect } from '@/components/ui/select';
import { buildOptions } from '@/utils/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { t } from 'i18next';
import { memo } from 'react';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import {
  TavilyExtractDepth,
  TavilyExtractFormat,
  initialTavilyExtractValues,
} from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { buildOutputList } from '../../utils/build-output-list';
import { ApiKeyField } from '../components/api-key-field';
import { FormWrapper } from '../components/form-wrapper';
import { Output } from '../components/output';
import { PromptEditor } from '../components/prompt-editor';
import { TavilyFormSchema } from '../tavily-form';

const outputList = buildOutputList(initialTavilyExtractValues.outputs);

function TavilyExtractForm({ node }: INextOperatorForm) {
  const values = useFormValues(initialTavilyExtractValues, node);

  const FormSchema = z.object({
    ...TavilyFormSchema,
    urls: z.string(),
    extract_depth: z.enum([
      TavilyExtractDepth.Advanced,
      TavilyExtractDepth.Basic,
    ]),
    format: z.enum([TavilyExtractFormat.Text, TavilyExtractFormat.Markdown]),
  });

  const form = useForm<z.infer<typeof FormSchema>>({
    defaultValues: values,
    resolver: zodResolver(FormSchema),
  });

  useWatchFormChange(node?.id, form);

  return (
    <Form {...form}>
      <FormWrapper>
        <FormContainer>
          <ApiKeyField></ApiKeyField>
        </FormContainer>
        <FormContainer>
          <FormField
            control={form.control}
            name="urls"
            render={({ field }) => (
              <FormItem>
                <FormLabel>URL</FormLabel>
                <FormControl>
                  <PromptEditor
                    {...field}
                    multiLine={false}
                    showToolbar={false}
                  ></PromptEditor>
                </FormControl>
                <FormMessage />
              </FormItem>
            )}
          />
          <FormField
            control={form.control}
            name="extract_depth"
            render={({ field }) => (
              <FormItem>
                <FormLabel>{t('flow.extractDepth')}</FormLabel>
                <FormControl>
                  <RAGFlowSelect
                    placeholder="shadcn"
                    {...field}
                    options={buildOptions(TavilyExtractDepth, t, 'flow')}
                  />
                </FormControl>
                <FormMessage />
              </FormItem>
            )}
          />
          <FormField
            control={form.control}
            name="format"
            render={({ field }) => (
              <FormItem>
                <FormLabel>{t('flow.format')}</FormLabel>
                <FormControl>
                  <RAGFlowSelect
                    placeholder="shadcn"
                    {...field}
                    options={buildOptions(TavilyExtractFormat)}
                  />
                </FormControl>
                <FormMessage />
              </FormItem>
            )}
          />
        </FormContainer>
      </FormWrapper>
      <div className="p-5">
        <Output list={outputList}></Output>
      </div>
    </Form>
  );
}

export default memo(TavilyExtractForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/tavily-extract-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (17): @/components/form-container, @/components/ui/select, @/utils/form, @hookform/resolvers/zod, i18next, react, react-hook-form, zod, ../../hooks/use-form-values, ../../hooks/use-watch-form-change, ../../interface, ../../utils/build-output-list, ../components/api-key-field, ../components/form-wrapper, ../components/output, ../components/prompt-editor, ../tavily-form

## Detailed Component Breakdown

### Component/Function: `TavilyExtractForm`

### Component/Function: `FormSchema`


## Dependencies & Imports

- `../../hooks/use-form-values`
- `../../hooks/use-watch-form-change`
- `../../interface`
- `../../utils/build-output-list`
- `../components/api-key-field`
- `../components/form-wrapper`
- `../components/output`
- `../components/prompt-editor`
- `../tavily-form`
- `@/components/form-container`
- `@/components/ui/select`
- `@/utils/form`
- `@hookform/resolvers/zod`
- `i18next`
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

- Potential test files: `web/src/pages/agent/form/tavily-extract-form/index.tsx`, `web/src/pages/agent/form/tavily-extract-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

18 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.300395*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
