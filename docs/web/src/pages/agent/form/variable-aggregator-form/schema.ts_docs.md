# Documentation: schema.ts

**Path**: `web/src/pages/agent/form/variable-aggregator-form/schema.ts`  
**Lines**: 16  
**Size**: 392 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { z } from 'zod';

export const VariableAggregatorSchema = {
  groups: z.array(
    z.object({
      group_name: z.string(),
      variables: z.array(z.object({ value: z.string().optional() })),
      type: z.string().optional(),
    }),
  ),
};

export const FormSchema = z.object(VariableAggregatorSchema);

export type VariableAggregatorFormSchemaType = z.infer<typeof FormSchema>;

```

## Overview

**Imports** (1 total):
```typescript
import { z } from 'zod';
```

**Type Definitions** (1): VariableAggregatorFormSchemaType

**Functions/Constants** (2): VariableAggregatorSchema, FormSchema


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (1): zod

**Related Files in `web/src/pages/agent/form/variable-aggregator-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_schema.ts`, `schema_test.ts`