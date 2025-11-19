# File Documentation: use-delete-graph.ts

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-graph/use-delete-graph.ts`
- **Type**: TypeScript Source Code
- **Size**: 669 bytes (0.65 KB)
- **Lines**: 22
- **Words**: 50
- **Characters**: 669
- **Last Modified**: 2025-11-19T02:13:24.535585
- **Extension**: `.ts`

## Original Source

```typescript
import {
  useKnowledgeBaseId,
  useRemoveKnowledgeGraph,
} from '@/hooks/knowledge-hooks';
import { useCallback } from 'react';
import { useNavigate } from 'umi';

export function useDeleteKnowledgeGraph() {
  const { removeKnowledgeGraph, loading } = useRemoveKnowledgeGraph();
  const navigate = useNavigate();
  const knowledgeBaseId = useKnowledgeBaseId();

  const handleDeleteKnowledgeGraph = useCallback(async () => {
    const ret = await removeKnowledgeGraph();
    if (ret === 0) {
      navigate(`/knowledge/dataset?id=${knowledgeBaseId}`);
    }
  }, [knowledgeBaseId, navigate, removeKnowledgeGraph]);

  return { handleDeleteKnowledgeGraph, loading };
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/add-knowledge/components/knowledge-graph/use-delete-graph.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useDeleteKnowledgeGraph
**Imports** (2): react, umi

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `react`
- `umi`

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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-graph/use-delete-graph.ts`, `web/src/pages/add-knowledge/components/knowledge-graph/use-delete-graph.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [use-delete-graph.ts_kw.md](./use-delete-graph.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.374739*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
