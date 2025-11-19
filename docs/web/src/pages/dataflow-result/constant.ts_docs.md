# File Documentation: constant.ts

## File Metadata
- **Path**: `web/src/pages/dataflow-result/constant.ts`
- **Type**: TypeScript Source Code
- **Size**: 583 bytes (0.57 KB)
- **Lines**: 26
- **Words**: 47
- **Characters**: 583
- **Last Modified**: 2025-11-19T02:13:24.724587
- **Extension**: `.ts`

## Original Source

```typescript
export enum ChunkTextMode {
  Full = 'full',
  Ellipse = 'ellipse',
}

export enum TimelineNodeType {
  begin = 'file',
  parser = 'parser',
  contextGenerator = 'extractor',
  titleSplitter = 'hierarchicalMerger',
  characterSplitter = 'splitter',
  tokenizer = 'tokenizer',
  end = 'end',
}

export enum PipelineResultSearchParams {
  DocumentId = 'doc_id',
  KnowledgeId = 'knowledgeId',
  Type = 'type',
  IsReadOnly = 'is_read_only',
  AgentId = 'agent_id',
  AgentTitle = 'agent_title',
  CreatedBy = 'created_by', // Who uploaded the file
  DocumentExtension = 'extension',
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataflow-result/constant.ts`.

## Structure Analysis

**Exports** (3): enum, enum, enum

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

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

- Potential test files: `web/src/pages/dataflow-result/constant.ts`, `web/src/pages/dataflow-result/constant.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [constant.ts_kw.md](./constant.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.186346*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
