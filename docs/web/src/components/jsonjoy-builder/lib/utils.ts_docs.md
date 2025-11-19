# Documentation: utils.ts

**Path**: `web/src/components/jsonjoy-builder/lib/utils.ts`  
**Lines**: 47  
**Size**: 1266 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (4 total):
```typescript
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';
import type { Translation } from '../i18n/translation-keys.ts';
import type { SchemaType } from '../types/json-schema';
```

**Type Definitions** (2): ClassValue, display

**Functions/Constants** (3): cn, getTypeColor, getTypeLabel


## Detailed Component Walkthrough

### `cn`
**Type**: Function/Component
**Parameters**: `...inputs: ClassValue[]`

### `getTypeColor`
**Type**: Function/Component
**Parameters**: `type: SchemaType`

### `getTypeLabel`
**Type**: Function/Component
**Parameters**: `t: Translation, type: SchemaType`


## Dependencies and Relationships

**External Dependencies** (2): clsx, tailwind-merge
**Relative Imports** (2): ../i18n/translation-keys.ts, ../types/json-schema

**Related Files in `web/src/components/jsonjoy-builder/lib/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_utils.ts`, `utils_test.ts`