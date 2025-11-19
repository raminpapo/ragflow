# File Documentation: schema.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/invoke-form/schema.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,793 bytes (1.75 KB)
- **Lines**: 68
- **Words**: 221
- **Characters**: 1,793
- **Last Modified**: 2025-11-19T02:13:24.616586
- **Extension**: `.ts`

## Original Source

```typescript
import { z } from 'zod';

export const VariableFormSchema = z.object({
  key: z.string(),
  ref: z.string(),
  value: z.string(),
});

// {user_id} or {component@variable}
const placeholderRegex = /\{([a-zA-Z_][a-zA-Z0-9_.@-]*)\}/g;

// URL validation schema that accepts:
// 1. Standard URLs (e.g. https://example.com/api)
// 2. URLs with variable placeholders in curly braces (e.g. https://api/{user_id}/posts)
const urlValidation = z.string().refine(
  (val) => {
    if (!val) return false;

    const hasPlaceholders = val.includes('{') && val.includes('}');
    const matches = [...val.matchAll(placeholderRegex)];

    if (hasPlaceholders) {
      if (
        !matches.length ||
        matches.some((m) => !/^[a-zA-Z_][a-zA-Z0-9_.@-]*$/.test(m[1]))
      )
        return false;

      if ((val.match(/{/g) || []).length !== (val.match(/}/g) || []).length)
        return false;

      const testURL = val.replace(placeholderRegex, 'placeholder');

      return isValidURL(testURL);
    }

    return isValidURL(val);
  },
  {
    message: 'Must be a valid URL or URL with variable placeholders',
  },
);

function isValidURL(str: string): boolean {
  try {
    // Try to construct a full URL; prepend http:// if protocol is missing
    new URL(str.startsWith('http') ? str : `http://${str}`);
    return true;
  } catch {
    // Allow relative paths (e.g. /api/users) if needed
    return /^\/[a-zA-Z0-9]/.test(str);
  }
}

export const FormSchema = z.object({
  url: urlValidation,
  method: z.string(),
  timeout: z.number(),
  headers: z.string(),
  proxy: z.string().url(),
  clean_html: z.boolean(),
  variables: z.array(VariableFormSchema),
});

export type FormSchemaType = z.infer<typeof FormSchema>;

export type VariableFormSchemaType = z.infer<typeof VariableFormSchema>;

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/invoke-form/schema.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (4): VariableFormSchema, FormSchema, type, type
**Imports** (1): zod

## Detailed Component Breakdown

### Component/Function: `VariableFormSchema`

### Component/Function: `FormSchema`


## Dependencies & Imports

- `zod`

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

No specific performance or security concerns detected in automated analysis.

## Related Files

- Potential test files: `web/src/pages/agent/form/invoke-form/schema.ts`, `web/src/pages/agent/form/invoke-form/schema.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [schema.ts_kw.md](./schema.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.152037*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
