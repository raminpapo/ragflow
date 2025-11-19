# Documentation: component-util.ts

**Path**: `web/src/utils/component-util.ts`  
**Lines**: 14  
**Size**: 329 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
export function buildSelectOptions(
  list: Array<any>,
  keyName?: string,
  valueName?: string,
) {
  if (!Array.isArray(list) || !list.length) {
    return [];
  }
  if (keyName && valueName) {
    return list.map((x) => ({ label: x[valueName], value: x[keyName] }));
  }
  return list.map((x) => ({ label: x, value: x }));
}

```

## Overview

**Functions/Constants** (1): buildSelectOptions


## Detailed Component Walkthrough

### `buildSelectOptions`
**Type**: Function/Component
**Parameters**: `
  list: Array<any>,
  keyName?: string,
  valueName?: string,
`


## Dependencies and Relationships


**Related Files in `web/src/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_component-util.ts`, `component-util_test.ts`