# Documentation: use-submit-form.ts

**Path**: `web/src/pages/agent/form/exesql-form/use-submit-form.ts`  
**Lines**: 45  
**Size**: 1055 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useTestDbConnect } from '@/hooks/use-agent-request';
import { useCallback } from 'react';
import { z } from 'zod';

export const ExeSQLFormSchema = {
  db_type: z.string().min(1),
  database: z.string().min(1),
  username: z.string().min(1),
  host: z.string().min(1),
  port: z.number(),
  password: z.string().optional().or(z.literal('')),
  max_records: z.number(),
};

export const FormSchema = z
  .object({
    sql: z.string().optional(),
    ...ExeSQLFormSchema,
  })
  .superRefine((v, ctx) => {
    if (
      v.db_type !== 'trino' &&
      !(v.password && v.password.trim().length > 0)
    ) {
      ctx.addIssue({
        code: z.ZodIssueCode.custom,
        path: ['password'],
        message: 'String must contain at least 1 character(s)',
      });
    }
  });

export function useSubmitForm() {
  const { testDbConnect, loading } = useTestDbConnect();

  const onSubmit = useCallback(
    async (data: z.infer<typeof FormSchema>) => {
      testDbConnect(data);
    },
    [testDbConnect],
  );

  return { loading, onSubmit };
}

```

## Overview

**Imports** (3 total):
```typescript
import { useTestDbConnect } from '@/hooks/use-agent-request';
import { useCallback } from 'react';
import { z } from 'zod';
```

**Functions/Constants** (4): ExeSQLFormSchema, FormSchema, useSubmitForm, onSubmit


## Detailed Component Walkthrough

### `useSubmitForm`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/use-agent-request, react, zod

**Related Files in `web/src/pages/agent/form/exesql-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-submit-form.ts`, `use-submit-form_test.ts`