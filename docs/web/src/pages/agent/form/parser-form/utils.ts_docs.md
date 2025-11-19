# Documentation: utils.ts

**Path**: `web/src/pages/agent/form/parser-form/utils.ts`  
**Lines**: 4  
**Size**: 105 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
export function buildFieldNameWithPrefix(name: string, prefix: string) {
  return `${prefix}.${name}`;
}

```

## Overview

**Functions/Constants** (1): buildFieldNameWithPrefix


## Detailed Component Walkthrough

### `buildFieldNameWithPrefix`
**Type**: Function/Component
**Parameters**: `name: string, prefix: string`


## Dependencies and Relationships


**Related Files in `web/src/pages/agent/form/parser-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_utils.ts`, `utils_test.ts`