# Documentation: schema.ts

**Path**: `web/src/pages/agent/form/code-form/schema.ts`  
**Lines**: 15  
**Size**: 509 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { ProgrammingLanguage } from '@/constants/agent';
import { z } from 'zod';

export const FormSchema = z.object({
  lang: z.enum([ProgrammingLanguage.Python, ProgrammingLanguage.Javascript]),
  script: z.string(),
  arguments: z.array(z.object({ name: z.string(), type: z.string() })),
  outputs: z.union([
    z.array(z.object({ name: z.string(), type: z.string() })).optional(),
    z.object({ name: z.string(), type: z.string() }),
  ]),
});

export type FormSchemaType = z.infer<typeof FormSchema>;

```

## Overview

**Imports** (2 total):
```typescript
import { ProgrammingLanguage } from '@/constants/agent';
import { z } from 'zod';
```

**Type Definitions** (1): FormSchemaType

**Functions/Constants** (1): FormSchema


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (2): @/constants/agent, zod

**Related Files in `web/src/pages/agent/form/code-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_schema.ts`, `schema_test.ts`