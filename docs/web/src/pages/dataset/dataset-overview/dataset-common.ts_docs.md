# File Documentation: dataset-common.ts

## File Metadata
- **Path**: `web/src/pages/dataset/dataset-overview/dataset-common.ts`
- **Type**: TypeScript Source Code
- **Size**: 296 bytes (0.29 KB)
- **Lines**: 15
- **Words**: 24
- **Characters**: 296
- **Last Modified**: 2025-11-19T02:13:24.726587
- **Extension**: `.ts`

## Original Source

```typescript
export enum LogTabs {
  FILE_LOGS = 'fileLogs',
  DATASET_LOGS = 'datasetLogs',
}

export enum ProcessingType {
  knowledgeGraph = 'GraphRAG',
  raptor = 'RAPTOR',
}

export const ProcessingTypeMap = {
  [ProcessingType.knowledgeGraph]: 'Knowledge Graph',
  [ProcessingType.raptor]: 'RAPTOR',
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataset/dataset-overview/dataset-common.ts`.

## Structure Analysis

**Exports** (3): enum, enum, ProcessingTypeMap

## Detailed Component Breakdown

### Component/Function: `ProcessingTypeMap`


## Dependencies & Imports

No dependencies detected.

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

- Potential test files: `web/src/pages/dataset/dataset-overview/dataset-common.ts`, `web/src/pages/dataset/dataset-overview/dataset-common.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [dataset-common.ts_kw.md](./dataset-common.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.215258*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
