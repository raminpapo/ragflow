# Documentation: util.ts

**Path**: `web/src/pages/files/util.ts`  
**Lines**: 8  
**Size**: 177 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
export function isFolderType(type: string) {
  return type === 'folder';
}

export function isKnowledgeBaseType(sourceType: string) {
  return sourceType === 'knowledgebase';
}

```

## Overview

**Functions/Constants** (2): isFolderType, isKnowledgeBaseType


## Detailed Component Walkthrough

### `isFolderType`
**Type**: Function/Component
**Parameters**: `type: string`

### `isKnowledgeBaseType`
**Type**: Function/Component
**Parameters**: `sourceType: string`


## Dependencies and Relationships


**Related Files in `web/src/pages/files/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_util.ts`, `util_test.ts`