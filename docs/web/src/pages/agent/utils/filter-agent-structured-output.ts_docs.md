# File Documentation: filter-agent-structured-output.ts

## File Metadata
- **Path**: `web/src/pages/agent/utils/filter-agent-structured-output.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,423 bytes (1.39 KB)
- **Lines**: 55
- **Words**: 135
- **Characters**: 1,423
- **Last Modified**: 2025-11-19T02:13:24.678587
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/utils/filter-agent-structured-output.ts`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (3): hasSpecificTypeChild, hasArrayChild, hasJsonSchemaChild
**Imports** (4): @/components/jsonjoy-builder, @/utils/canvas-util, lodash, ../constant

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../constant`
- `@/components/jsonjoy-builder`
- `@/utils/canvas-util`
- `lodash`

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

- Potential test files: `web/src/pages/agent/utils/filter-agent-structured-output.ts`, `web/src/pages/agent/utils/filter-agent-structured-output.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [filter-agent-structured-output.ts_kw.md](./filter-agent-structured-output.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.746874*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
