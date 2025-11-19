# Documentation: dataset-util.ts

**Path**: `web/src/utils/dataset-util.ts`  
**Lines**: 10  
**Size**: 304 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { DocumentParserType } from '@/constants/knowledge';

export function isKnowledgeGraphParser(parserId: DocumentParserType) {
  return parserId === DocumentParserType.KnowledgeGraph;
}

export function isNaiveParser(parserId: DocumentParserType) {
  return parserId === DocumentParserType.Naive;
}

```

## Overview

**Imports** (1 total):
```typescript
import { DocumentParserType } from '@/constants/knowledge';
```

**Functions/Constants** (2): isKnowledgeGraphParser, isNaiveParser


## Detailed Component Walkthrough

### `isKnowledgeGraphParser`
**Type**: Function/Component
**Parameters**: `parserId: DocumentParserType`

### `isNaiveParser`
**Type**: Function/Component
**Parameters**: `parserId: DocumentParserType`


## Dependencies and Relationships

**External Dependencies** (1): @/constants/knowledge

**Related Files in `web/src/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_dataset-util.ts`, `dataset-util_test.ts`