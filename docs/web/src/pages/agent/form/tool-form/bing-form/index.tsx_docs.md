# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/tool-form/bing-form/index.tsx`  
**Lines**: 33  
**Size**: 856 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Form } from '@/components/ui/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo } from 'react';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { BingFormSchema, BingFormWidgets } from '../../bing-form';
import { FormWrapper } from '../../components/form-wrapper';
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';

export const FormSchema = z.object(BingFormSchema);

function BingForm() {
  const defaultValues = useValues();

  const form = useForm<z.infer<typeof FormSchema>>({
    resolver: zodResolver(FormSchema),
    defaultValues,
  });

  useWatchFormChange(form);

  return (
    <Form {...form}>
      <FormWrapper>
        <BingFormWidgets></BingFormWidgets>
      </FormWrapper>
    </Form>
  );
}

export default memo(BingForm);

```

## Overview

**Imports** (9 total):
```typescript
import { Form } from '@/components/ui/form';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo } from 'react';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { BingFormSchema, BingFormWidgets } from '../../bing-form';
import { FormWrapper } from '../../components/form-wrapper';
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';
```

**Functions/Constants** (4): FormSchema, BingForm, defaultValues, form


## Detailed Component Walkthrough

### `BingForm`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (5): @/components/ui/form, @hookform/resolvers/zod, react, react-hook-form, zod
**Relative Imports** (4): ../../bing-form, ../../components/form-wrapper, ../use-values, ../use-watch-change

**Related Files in `web/src/pages/agent/form/tool-form/bing-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`