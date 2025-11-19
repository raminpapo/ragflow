# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/tool-form/google-scholar-form/index.tsx`  
**Lines**: 39  
**Size**: 1056 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { FormContainer } from '@/components/form-container';
import { Form } from '@/components/ui/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo } from 'react';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { FormWrapper } from '../../components/form-wrapper';
import {
  GoogleScholarFormPartialSchema,
  GoogleScholarFormWidgets,
} from '../../google-scholar-form';
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';

function GoogleScholarForm() {
  const values = useValues();

  const FormSchema = z.object(GoogleScholarFormPartialSchema);

  const form = useForm<z.infer<typeof FormSchema>>({
    defaultValues: values,
    resolver: zodResolver(FormSchema),
  });

  useWatchFormChange(form);

  return (
    <Form {...form}>
      <FormWrapper>
        <FormContainer>
          <GoogleScholarFormWidgets></GoogleScholarFormWidgets>
        </FormContainer>
      </FormWrapper>
    </Form>
  );
}

export default memo(GoogleScholarForm);

```

## Overview

**Imports** (10 total):
```typescript
import { FormContainer } from '@/components/form-container';
import { Form } from '@/components/ui/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo } from 'react';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { FormWrapper } from '../../components/form-wrapper';
import {
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';
```

**Functions/Constants** (4): GoogleScholarForm, values, FormSchema, form


## Detailed Component Walkthrough

### `GoogleScholarForm`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (6): @/components/form-container, @/components/ui/form, @hookform/resolvers/zod, react, react-hook-form, zod
**Relative Imports** (3): ../../components/form-wrapper, ../use-values, ../use-watch-change

**Related Files in `web/src/pages/agent/form/tool-form/google-scholar-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`