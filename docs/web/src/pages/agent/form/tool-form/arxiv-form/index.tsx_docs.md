# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/tool-form/arxiv-form/index.tsx`  
**Lines**: 36  
**Size**: 986 bytes  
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
import { ArXivFormPartialSchema, ArXivFormWidgets } from '../../arxiv-form';
import { FormWrapper } from '../../components/form-wrapper';
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';

function ArXivForm() {
  const values = useValues();

  const FormSchema = z.object(ArXivFormPartialSchema);

  const form = useForm<z.infer<typeof FormSchema>>({
    defaultValues: values,
    resolver: zodResolver(FormSchema),
  });

  useWatchFormChange(form);

  return (
    <Form {...form}>
      <FormWrapper>
        <FormContainer>
          <ArXivFormWidgets></ArXivFormWidgets>
        </FormContainer>
      </FormWrapper>
    </Form>
  );
}

export default memo(ArXivForm);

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
import { ArXivFormPartialSchema, ArXivFormWidgets } from '../../arxiv-form';
import { FormWrapper } from '../../components/form-wrapper';
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';
```

**Functions/Constants** (4): ArXivForm, values, FormSchema, form


## Detailed Component Walkthrough

### `ArXivForm`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (6): @/components/form-container, @/components/ui/form, @hookform/resolvers/zod, react, react-hook-form, zod
**Relative Imports** (4): ../../arxiv-form, ../../components/form-wrapper, ../use-values, ../use-watch-change

**Related Files in `web/src/pages/agent/form/tool-form/arxiv-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`