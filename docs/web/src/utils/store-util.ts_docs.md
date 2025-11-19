# Documentation: store-util.ts

**Path**: `web/src/utils/store-util.ts`  
**Lines**: 15  
**Size**: 337 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
export const getOneNamespaceEffectsLoading = (
  namespace: string,
  effects: Record<string, boolean>,
  effectNames: Array<string>,
) => {
  return effectNames.some(
    (effectName) => effects[`${namespace}/${effectName}`],
  );
};

export const delay = (ms: number) =>
  new Promise((resolve) => {
    setTimeout(resolve, ms);
  });

```

## Overview

**Functions/Constants** (2): getOneNamespaceEffectsLoading, delay


## Detailed Component Walkthrough

### `getOneNamespaceEffectsLoading`
**Type**: Function/Component
**Parameters**: `
  namespace: string,
  effects: Record<string, boolean>,
  effectNames: Array<string>,
`

### `delay`
**Type**: Function/Component
**Parameters**: `ms: number`


## Dependencies and Relationships


**Related Files in `web/src/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_store-util.ts`, `store-util_test.ts`