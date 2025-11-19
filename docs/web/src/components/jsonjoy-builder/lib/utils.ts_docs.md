# File Documentation: utils.ts

## File Metadata
- **Path**: `web/src/components/jsonjoy-builder/lib/utils.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,266 bytes (1.24 KB)
- **Lines**: 47
- **Words**: 150
- **Characters**: 1,266
- **Last Modified**: 2025-11-19T02:13:24.429584
- **Extension**: `.ts`

## Original Source

```typescript
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';
import type { Translation } from '../i18n/translation-keys.ts';
import type { SchemaType } from '../types/json-schema';

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

// Helper functions for backward compatibility
export const getTypeColor = (type: SchemaType): string => {
  switch (type) {
    case 'string':
      return 'text-blue-500 bg-blue-50';
    case 'number':
    case 'integer':
      return 'text-purple-500 bg-purple-50';
    case 'boolean':
      return 'text-green-500 bg-green-50';
    case 'object':
      return 'text-orange-500 bg-orange-50';
    case 'array':
      return 'text-pink-500 bg-pink-50';
    case 'null':
      return 'text-gray-500 bg-gray-50';
  }
};

// Get type display label
export const getTypeLabel = (t: Translation, type: SchemaType): string => {
  switch (type) {
    case 'string':
      return t.schemaTypeString;
    case 'number':
    case 'integer':
      return t.schemaTypeNumber;
    case 'boolean':
      return t.schemaTypeBoolean;
    case 'object':
      return t.schemaTypeObject;
    case 'array':
      return t.schemaTypeArray;
    case 'null':
      return t.schemaTypeNull;
  }
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/components/jsonjoy-builder/lib/utils.ts`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (3): cn, getTypeColor, getTypeLabel
**Imports** (4): clsx, tailwind-merge, ../i18n/translation-keys.ts, ../types/json-schema

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../i18n/translation-keys.ts`
- `../types/json-schema`
- `clsx`
- `tailwind-merge`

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

- Potential test files: `web/src/components/jsonjoy-builder/lib/utils.ts`, `web/src/components/jsonjoy-builder/lib/utils.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [utils.ts_kw.md](./utils.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.198686*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
