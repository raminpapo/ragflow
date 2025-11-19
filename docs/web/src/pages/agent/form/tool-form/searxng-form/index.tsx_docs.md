# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/tool-form/searxng-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,502 bytes (1.47 KB)
- **Lines**: 59
- **Words**: 139
- **Characters**: 1,502
- **Last Modified**: 2025-11-19T02:13:24.646586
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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/tool-form/searxng-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (10): @/components/form-container, @/components/top-n-item, @/components/ui/input, @/hooks/common-hooks, @hookform/resolvers/zod, react, react-hook-form, zod, ../use-values, ../use-watch-change

## Detailed Component Breakdown

### Component/Function: `FormSchema`

### Component/Function: `SearXNGForm`


## Dependencies & Imports

- `../use-values`
- `../use-watch-change`
- `@/components/form-container`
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

No specific performance or security concerns detected in automated analysis.

## Related Files

- Potential test files: `web/src/pages/agent/form/tool-form/searxng-form/index.tsx`, `web/src/pages/agent/form/tool-form/searxng-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.385589*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
