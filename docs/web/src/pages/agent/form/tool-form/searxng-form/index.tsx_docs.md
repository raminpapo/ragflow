# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/tool-form/searxng-form/index.tsx`  
**Lines**: 59  
**Size**: 1502 bytes  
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
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';

const FormSchema = z.object({
  searxng_url: z.string().min(1),
  top_n: z.string(),
});

function SearXNGForm() {
  const { t } = useTranslate('flow');
  const values = useValues();

  const form = useForm<z.infer<typeof FormSchema>>({
    defaultValues: values as any,
    resolver: zodResolver(FormSchema),
  });

  useWatchFormChange(form);

  return (
    <Form {...form}>
      <FormContainer>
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
    </Form>
  );
}

export default memo(SearXNGForm);

```

## Overview

**Imports** (11 total):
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
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';
```

**Functions/Constants** (4): FormSchema, SearXNGForm, values, form


## Detailed Component Walkthrough

### `SearXNGForm`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (8): @/components/form-container, @/components/top-n-item, @/components/ui/input, @/hooks/common-hooks, @hookform/resolvers/zod, react, react-hook-form, zod
**Relative Imports** (2): ../use-values, ../use-watch-change

**Related Files in `web/src/pages/agent/form/tool-form/searxng-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`