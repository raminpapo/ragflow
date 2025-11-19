# Documentation: llm-select-form.tsx

**Path**: `web/src/pages/next-chats/chat/llm-select-form.tsx`  
**Lines**: 37  
**Size**: 1085 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { LargeModelFormFieldWithoutFilter } from '@/components/large-model-form-field';
import { LlmSettingSchema } from '@/components/llm-setting-items/next';
import { Form } from '@/components/ui/form';
import { useFetchDialog } from '@/hooks/use-chat-request';
import { zodResolver } from '@hookform/resolvers/zod';
import { isEmpty } from 'lodash';
import { useEffect } from 'react';
import { useForm } from 'react-hook-form';
import { z } from 'zod';

export function LLMSelectForm() {
  const FormSchema = z.object(LlmSettingSchema);
  const { data } = useFetchDialog();

  const form = useForm<z.infer<typeof FormSchema>>({
    resolver: zodResolver(FormSchema),
    defaultValues: {
      llm_id: '',
    },
  });

  // const values = useWatch({ control: form.control, name: ['llm_id'] });

  useEffect(() => {
    if (!isEmpty(data)) {
      form.reset({ llm_id: data.llm_id, ...data.llm_setting });
    }
    form.reset(data);
  }, [data, form]);

  return (
    <Form {...form}>
      <LargeModelFormFieldWithoutFilter></LargeModelFormFieldWithoutFilter>
    </Form>
  );
}

```

## Overview

**Imports** (9 total):
```typescript
import { LargeModelFormFieldWithoutFilter } from '@/components/large-model-form-field';
import { LlmSettingSchema } from '@/components/llm-setting-items/next';
import { Form } from '@/components/ui/form';
import { useFetchDialog } from '@/hooks/use-chat-request';
import { zodResolver } from '@hookform/resolvers/zod';
import { isEmpty } from 'lodash';
import { useEffect } from 'react';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
```

**Functions/Constants** (4): LLMSelectForm, FormSchema, form, values


## Detailed Component Walkthrough

### `LLMSelectForm`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (9): @/components/large-model-form-field, @/components/llm-setting-items/next, @/components/ui/form, @/hooks/use-chat-request, @hookform/resolvers/zod, lodash, react, react-hook-form, zod

**Related Files in `web/src/pages/next-chats/chat/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_llm-select-form.tsx`, `llm-select-form_test.tsx`