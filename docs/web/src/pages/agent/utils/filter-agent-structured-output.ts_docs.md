# Documentation: filter-agent-structured-output.ts

**Path**: `web/src/pages/agent/utils/filter-agent-structured-output.ts`  
**Lines**: 55  
**Size**: 1423 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { JSONSchema } from '@/components/jsonjoy-builder';
import { getStructuredDatatype } from '@/utils/canvas-util';
import { get, isPlainObject, toLower } from 'lodash';
import { JsonSchemaDataType } from '../constant';

function predicate(types: string[], value: unknown) {
  return types.some(
    (x) =>
      toLower(x) === toLower(getStructuredDatatype(value).compositeDataType),
  );
}

export function hasSpecificTypeChild(
  data: Record<string, any> | Array<any>,
  types: string[] = [],
) {
  if (Array.isArray(data)) {
    for (const value of data) {
      if (isPlainObject(value) && predicate(types, value)) {
        return true;
      }
      if (hasSpecificTypeChild(value, types)) {
        return true;
      }
    }
  }

  if (isPlainObject(data)) {
    for (const value of Object.values(data)) {
      if (
        isPlainObject(value) &&
        predicate(types, value) &&
        get(data, 'type') !== JsonSchemaDataType.Array
      ) {
        return true;
      }

      if (hasSpecificTypeChild(value, types)) {
        return true;
      }
    }
  }

  return false;
}

export function hasArrayChild(data: Record<string, any> | Array<any>) {
  return hasSpecificTypeChild(data, [JsonSchemaDataType.Array]);
}

export function hasJsonSchemaChild(data: JSONSchema) {
  const properties = get(data, 'properties') ?? {};
  return isPlainObject(properties) && Object.keys(properties).length > 0;
}

```

## Overview

**Imports** (4 total):
```typescript
import { JSONSchema } from '@/components/jsonjoy-builder';
import { getStructuredDatatype } from '@/utils/canvas-util';
import { get, isPlainObject, toLower } from 'lodash';
import { JsonSchemaDataType } from '../constant';
```

**Functions/Constants** (7): predicate, hasSpecificTypeChild, value, value, hasArrayChild, hasJsonSchemaChild, properties


## Detailed Component Walkthrough

### `predicate`
**Type**: Function/Component
**Parameters**: `types: string[], value: unknown`

### `hasSpecificTypeChild`
**Type**: Function/Component
**Parameters**: `
  data: Record<string, any> | Array<any>,
  types: string[] = [],
`

### `hasArrayChild`
**Type**: Function/Component
**Parameters**: `data: Record<string, any> | Array<any>`

### `hasJsonSchemaChild`
**Type**: Function/Component
**Parameters**: `data: JSONSchema`


## Dependencies and Relationships

**External Dependencies** (3): @/components/jsonjoy-builder, @/utils/canvas-util, lodash
**Relative Imports** (1): ../constant

**Related Files in `web/src/pages/agent/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_filter-agent-structured-output.ts`, `filter-agent-structured-output_test.ts`