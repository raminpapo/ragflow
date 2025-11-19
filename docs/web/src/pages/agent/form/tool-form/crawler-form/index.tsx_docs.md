# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/tool-form/crawler-form/index.tsx`  
**Lines**: 40  
**Size**: 980 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (8 total):
```typescript
import { Form } from '@/components/ui/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { FormWrapper } from '../../components/form-wrapper';
import {
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';
```

**Functions/Constants** (4): FormSchema, CrawlerForm, defaultValues, form


## Detailed Component Walkthrough

### `CrawlerForm`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/components/ui/form, @hookform/resolvers/zod, react-hook-form, zod
**Relative Imports** (3): ../../components/form-wrapper, ../use-values, ../use-watch-change

**Related Files in `web/src/pages/agent/form/tool-form/crawler-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`