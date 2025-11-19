# File Documentation: dataset-util.ts

## File Metadata
- **Path**: `web/src/utils/dataset-util.ts`
- **Type**: TypeScript Source Code
- **Size**: 304 bytes (0.30 KB)
- **Lines**: 10
- **Words**: 23
- **Characters**: 304
- **Last Modified**: 2025-11-19T02:13:24.855589
- **Extension**: `.ts`

## Original Source

```typescript
import { DocumentParserType } from '@/constants/knowledge';

export function isKnowledgeGraphParser(parserId: DocumentParserType) {
  return parserId === DocumentParserType.KnowledgeGraph;
}

export function isNaiveParser(parserId: DocumentParserType) {
  return parserId === DocumentParserType.Naive;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/utils/dataset-util.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): isKnowledgeGraphParser, isNaiveParser
**Imports** (1): @/constants/knowledge

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/constants/knowledge`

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

- Potential test files: `web/src/utils/dataset-util.ts`, `web/src/utils/dataset-util.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [dataset-util.ts_kw.md](./dataset-util.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.440526*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
