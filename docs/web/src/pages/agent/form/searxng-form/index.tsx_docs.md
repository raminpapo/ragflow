# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/searxng-form/index.tsx`  
**Lines**: 74  
**Size**: 2221 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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
import { Input } from '@/components/ui/input';
import { useTranslate } from '@/hooks/common-hooks';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo } from 'react';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { initialSearXNGValues } from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { buildOutputList } from '../../utils/build-output-list';
import { FormWrapper } from '../components/form-wrapper';
import { Output } from '../components/output';
import { QueryVariable } from '../components/query-variable';

const FormSchema = z.object({
  query: z.string(),
  searxng_url: z.string().min(1),
  top_n: z.string(),
});

const outputList = buildOutputList(initialSearXNGValues.outputs);

function SearXNGForm({ node }: INextOperatorForm) {
  const { t } = useTranslate('flow');
  const defaultValues = useFormValues(initialSearXNGValues, node);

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
          <TopNFormField></TopNFormField>
          <FormField
            control={form.control}
            name="searxng_url"
            render={({ field }) => (
              <FormItem>
                <FormLabel>SearXNG URL</FormLabel>
                <FormControl>
                  <Input {...field} placeholder="http://localhost:4000" />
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

export default memo(SearXNGForm);

```

## Overview

**Imports** (17 total):
```typescript
import { FormContainer } from '@/components/form-container';
import { TopNFormField } from '@/components/top-n-item';
import {
import { Input } from '@/components/ui/input';
import { useTranslate } from '@/hooks/common-hooks';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo } from 'react';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { initialSearXNGValues } from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { buildOutputList } from '../../utils/build-output-list';
import { FormWrapper } from '../components/form-wrapper';
... and 2 more imports
```

**Functions/Constants** (5): FormSchema, outputList, SearXNGForm, defaultValues, form


## Detailed Component Walkthrough

### `SearXNGForm`
**Type**: Function/Component
**Parameters**: `{ node }: INextOperatorForm`


## Dependencies and Relationships

**External Dependencies** (8): @/components/form-container, @/components/top-n-item, @/components/ui/input, @/hooks/common-hooks, @hookform/resolvers/zod, react, react-hook-form, zod
**Relative Imports** (8): ../../constant, ../../hooks/use-form-values, ../../hooks/use-watch-form-change, ../../interface, ../../utils/build-output-list, ../components/form-wrapper, ../components/output, ../components/query-variable

**Related Files in `web/src/pages/agent/form/searxng-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`