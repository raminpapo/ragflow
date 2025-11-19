# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/tool-form/crawler-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 980 bytes (0.96 KB)
- **Lines**: 40
- **Words**: 82
- **Characters**: 980
- **Last Modified**: 2025-11-19T02:13:24.639586
- **Extension**: `.tsx`

## Original Source

```tsx
import { Form } from '@/components/ui/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { FormWrapper } from '../../components/form-wrapper';
import {
  CrawlerExtractTypeFormField,
  CrawlerFormSchema,
  CrawlerProxyFormField,
} from '../../crawler-form';
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';

export const FormSchema = z.object({
  ...CrawlerFormSchema,
});

const CrawlerForm = () => {
  const defaultValues = useValues();

  const form = useForm({
    defaultValues: defaultValues,
    resolver: zodResolver(FormSchema),
    mode: 'onChange',
  });

  useWatchFormChange(form);

  return (
    <Form {...form}>
      <FormWrapper>
        <CrawlerProxyFormField></CrawlerProxyFormField>
        <CrawlerExtractTypeFormField></CrawlerExtractTypeFormField>
      </FormWrapper>
    </Form>
  );
};

export default CrawlerForm;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/tool-form/crawler-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): FormSchema, CrawlerForm
**Imports** (7): @/components/ui/form, @hookform/resolvers/zod, react-hook-form, zod, ../../components/form-wrapper, ../use-values, ../use-watch-change

## Detailed Component Breakdown

### Component/Function: `FormSchema`

### Component/Function: `CrawlerForm`


## Dependencies & Imports

- `../../components/form-wrapper`
- `../use-values`
- `../use-watch-change`
- `@/components/ui/form`
- `@hookform/resolvers/zod`
- `react-hook-form`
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

- Potential test files: `web/src/pages/agent/form/tool-form/crawler-form/index.tsx`, `web/src/pages/agent/form/tool-form/crawler-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.333348*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
