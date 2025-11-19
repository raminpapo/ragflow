# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/tool-form/yahoo-finance-form/index.tsx`  
**Lines**: 41  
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
  YahooFinanceFormPartialSchema,
  YahooFinanceFormWidgets,
} from '../../yahoo-finance-form';
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';

const FormSchema = z.object({
  ...YahooFinanceFormPartialSchema,
});

function YahooFinanceForm() {
  const values = useValues();

  const form = useForm<z.infer<typeof FormSchema>>({
    defaultValues: values,
    resolver: zodResolver(FormSchema),
  });

  useWatchFormChange(form);

  return (
    <Form {...form}>
      <FormWrapper>
        <FormContainer>
          <YahooFinanceFormWidgets></YahooFinanceFormWidgets>
        </FormContainer>
      </FormWrapper>
    </Form>
  );
}

export default memo(YahooFinanceForm);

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

**Functions/Constants** (4): FormSchema, YahooFinanceForm, values, form


## Detailed Component Walkthrough

### `YahooFinanceForm`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (6): @/components/form-container, @/components/ui/form, @hookform/resolvers/zod, react, react-hook-form, zod
**Relative Imports** (3): ../../components/form-wrapper, ../use-values, ../use-watch-change

**Related Files in `web/src/pages/agent/form/tool-form/yahoo-finance-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`