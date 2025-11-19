# Documentation: constant.ts

**Path**: `web/src/pages/chunk/parsed-result/add-knowledge/constant.ts`  
**Lines**: 22  
**Size**: 528 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { KnowledgeRouteKey } from '@/constants/knowledge';

export const routeMap = {
  [KnowledgeRouteKey.Dataset]: 'Dataset',
  [KnowledgeRouteKey.Testing]: 'Retrieval testing',
  [KnowledgeRouteKey.Configuration]: 'Configuration',
};

export enum KnowledgeDatasetRouteKey {
  Chunk = 'chunk',
  File = 'file',
}

export const datasetRouteMap = {
  [KnowledgeDatasetRouteKey.Chunk]: 'Chunk',
  [KnowledgeDatasetRouteKey.File]: 'File Upload',
};

export * from '@/constants/knowledge';

export const TagRenameId = 'tagRename';

```

## Overview

**Imports** (1 total):
```typescript
import { KnowledgeRouteKey } from '@/constants/knowledge';
```

**Functions/Constants** (3): routeMap, datasetRouteMap, TagRenameId


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (1): @/constants/knowledge

**Related Files in `web/src/pages/chunk/parsed-result/add-knowledge/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_constant.ts`, `constant_test.ts`