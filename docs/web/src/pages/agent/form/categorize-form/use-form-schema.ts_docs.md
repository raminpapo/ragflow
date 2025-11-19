# Documentation: use-form-schema.ts

**Path**: `web/src/pages/agent/form/categorize-form/use-form-schema.ts`  
**Lines**: 33  
**Size**: 825 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { LlmSettingSchema } from '@/components/llm-setting-items/next';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';

export function useCreateCategorizeFormSchema() {
  const { t } = useTranslation();

  const FormSchema = z.object({
    query: z.string().optional(),
    parameter: z.string().optional(),
    ...LlmSettingSchema,
    message_history_window_size: z.coerce.number(),
    items: z.array(
      z
        .object({
          name: z.string().min(1, t('flow.nameMessage')).trim(),
          description: z.string().optional(),
          uuid: z.string(),
          examples: z
            .array(
              z.object({
                value: z.string(),
              }),
            )
            .optional(),
        })
        .optional(),
    ),
  });

  return FormSchema;
}

```

## Overview

**Imports** (3 total):
```typescript
import { LlmSettingSchema } from '@/components/llm-setting-items/next';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';
```

**Functions/Constants** (2): useCreateCategorizeFormSchema, FormSchema


## Detailed Component Walkthrough

### `useCreateCategorizeFormSchema`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/components/llm-setting-items/next, react-i18next, zod

**Related Files in `web/src/pages/agent/form/categorize-form/`**: See folder index

## Usage Examples

**Examples from documentation**:
```
z
            .array(
              z.object({
                value: z.string(),
              }),
            )
            .optional(),
        })
        .optional(),
    ),
  });
```


## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-form-schema.ts`, `use-form-schema_test.ts`