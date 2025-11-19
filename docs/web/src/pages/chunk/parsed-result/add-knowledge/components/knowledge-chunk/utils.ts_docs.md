# Documentation: utils.ts

**Path**: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/utils.ts`  
**Lines**: 25  
**Size**: 531 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
export type FormListItem = {
  frequency: number;
  tag: string;
};

export function transformTagFeaturesArrayToObject(
  list: Array<FormListItem> = [],
) {
  return list.reduce<Record<string, number>>((pre, cur) => {
    pre[cur.tag] = cur.frequency;

    return pre;
  }, {});
}

export function transformTagFeaturesObjectToArray(
  object: Record<string, number> = {},
) {
  return Object.keys(object).reduce<Array<FormListItem>>((pre, key) => {
    pre.push({ frequency: object[key], tag: key });

    return pre;
  }, []);
}

```

## Overview

**Type Definitions** (1): FormListItem

**Functions/Constants** (2): transformTagFeaturesArrayToObject, transformTagFeaturesObjectToArray


## Detailed Component Walkthrough

### `transformTagFeaturesArrayToObject`
**Type**: Function/Component
**Parameters**: `
  list: Array<FormListItem> = [],
`

### `transformTagFeaturesObjectToArray`
**Type**: Function/Component
**Parameters**: `
  object: Record<string, number> = {},
`


## Dependencies and Relationships


**Related Files in `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_utils.ts`, `utils_test.ts`