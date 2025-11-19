# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/tool-form/exesql-form/index.tsx`  
**Lines**: 42  
**Size**: 1130 bytes  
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
import { ExeSQLFormWidgets } from '../../exesql-form';
import {
  ExeSQLFormSchema,
  useSubmitForm,
} from '../../exesql-form/use-submit-form';
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';

const FormSchema = z.object(ExeSQLFormSchema);

type FormType = z.infer<typeof FormSchema>;

const ExeSQLForm = () => {
  const { onSubmit, loading } = useSubmitForm();

  const defaultValues = useValues();

  const form = useForm<FormType>({
    resolver: zodResolver(FormSchema),
    defaultValues: defaultValues as FormType,
  });

  const onError = (error: any) => console.log(error);

  useWatchFormChange(form);

  return (
    <Form {...form}>
      <FormWrapper onSubmit={form.handleSubmit(onSubmit, onError)}>
        <ExeSQLFormWidgets loading={loading}></ExeSQLFormWidgets>
      </FormWrapper>
    </Form>
  );
};

export default ExeSQLForm;

```

## Overview

**Imports** (9 total):
```typescript
import { Form } from '@/components/ui/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { FormWrapper } from '../../components/form-wrapper';
import { ExeSQLFormWidgets } from '../../exesql-form';
import {
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';
```

**Type Definitions** (1): FormType

**Functions/Constants** (5): FormSchema, ExeSQLForm, defaultValues, form, onError


## Detailed Component Walkthrough

### `ExeSQLForm`
**Type**: Function/Component

### `onError`
**Type**: Function/Component
**Parameters**: `error: any`


## Dependencies and Relationships

**External Dependencies** (4): @/components/ui/form, @hookform/resolvers/zod, react-hook-form, zod
**Relative Imports** (4): ../../components/form-wrapper, ../../exesql-form, ../use-values, ../use-watch-change

**Related Files in `web/src/pages/agent/form/tool-form/exesql-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`