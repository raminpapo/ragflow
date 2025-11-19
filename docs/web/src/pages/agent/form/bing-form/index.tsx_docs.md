# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/bing-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,573 bytes (3.49 KB)
- **Lines**: 132
- **Words**: 277
- **Characters**: 3,573
- **Last Modified**: 2025-11-19T02:13:24.595586
- **Extension**: `.tsx`

## Original Source

```tsx
import { SelectWithSearch } from '@/components/originui/select-with-search';
import { TopNFormField } from '@/components/top-n-item';
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { useTranslate } from '@/hooks/common-hooks';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo, useMemo } from 'react';
import { useForm, useFormContext } from 'react-hook-form';
import { z } from 'zod';
import { initialBingValues } from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { BingCountryOptions, BingLanguageOptions } from '../../options';
import { FormWrapper } from '../components/form-wrapper';
import { QueryVariable } from '../components/query-variable';

export const BingFormSchema = {
  channel: z.string(),
  api_key: z.string(),
  country: z.string(),
  language: z.string(),
  top_n: z.number(),
};

export const FormSchema = z.object({
  query: z.string().optional(),
  ...BingFormSchema,
});

export function BingFormWidgets() {
  const form = useFormContext();
  const { t } = useTranslate('flow');

  const options = useMemo(() => {
    return ['Webpages', 'News'].map((x) => ({ label: x, value: x }));
  }, []);

  return (
    <>
      <TopNFormField></TopNFormField>
      <FormField
        control={form.control}
        name="channel"
        render={({ field }) => (
          <FormItem>
            <FormLabel>{t('channel')}</FormLabel>
            <FormControl>
              <SelectWithSearch {...field} options={options}></SelectWithSearch>
            </FormControl>
            <FormMessage />
          </FormItem>
        )}
      />
      <FormField
        control={form.control}
        name="api_key"
        render={({ field }) => (
          <FormItem>
            <FormLabel>{t('apiKey')}</FormLabel>
            <FormControl>
              <Input {...field}></Input>
            </FormControl>
            <FormMessage />
          </FormItem>
        )}
      />
      <FormField
        control={form.control}
        name="country"
        render={({ field }) => (
          <FormItem>
            <FormLabel>{t('country')}</FormLabel>
            <FormControl>
              <SelectWithSearch
                {...field}
                options={BingCountryOptions}
              ></SelectWithSearch>
            </FormControl>
            <FormMessage />
          </FormItem>
        )}
      />
      <FormField
        control={form.control}
        name="language"
        render={({ field }) => (
          <FormItem>
            <FormLabel>{t('language')}</FormLabel>
            <FormControl>
              <SelectWithSearch
                {...field}
                options={BingLanguageOptions}
              ></SelectWithSearch>
            </FormControl>
            <FormMessage />
          </FormItem>
        )}
      />
    </>
  );
}

function BingForm({ node }: INextOperatorForm) {
  const defaultValues = useFormValues(initialBingValues, node);

  const form = useForm<z.infer<typeof FormSchema>>({
    resolver: zodResolver(FormSchema),
    defaultValues,
  });

  useWatchFormChange(node?.id, form);

  return (
    <Form {...form}>
      <FormWrapper>
        <QueryVariable></QueryVariable>
        <BingFormWidgets></BingFormWidgets>
      </FormWrapper>
    </Form>
  );
}

export default memo(BingForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/bing-form/index.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (4): BingFormSchema, FormSchema, BingFormWidgets, memo
**Imports** (15): @/components/originui/select-with-search, @/components/top-n-item, @/components/ui/input, @/hooks/common-hooks, @hookform/resolvers/zod, react, react-hook-form, zod, ../../constant, ../../hooks/use-form-values, ../../hooks/use-watch-form-change, ../../interface, ../../options, ../components/form-wrapper, ../components/query-variable

## Detailed Component Breakdown

### Component/Function: `BingFormSchema`

### Component/Function: `FormSchema`

### Component/Function: `BingFormWidgets`

### Component/Function: `BingForm`


## Dependencies & Imports

- `../../constant`
- `../../hooks/use-form-values`
- `../../hooks/use-watch-form-change`
- `../../interface`
- `../../options`
- `../components/form-wrapper`
- `../components/query-variable`
- `@/components/originui/select-with-search`
- `@/components/top-n-item`
- `@/components/ui/input`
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

⚠️ **Security**: This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper handling.

## Related Files

- Potential test files: `web/src/pages/agent/form/bing-form/index.tsx`, `web/src/pages/agent/form/bing-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

18 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.960519*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
