# File Documentation: use-delete-graph.ts

## File Metadata
- **Path**: `web/src/pages/dataset/knowledge-graph/use-delete-graph.ts`
- **Type**: TypeScript Source Code
- **Size**: 690 bytes (0.67 KB)
- **Lines**: 20
- **Words**: 56
- **Characters**: 690
- **Last Modified**: 2025-11-19T02:13:24.750588
- **Extension**: `.ts`

## Original Source

```typescript
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useRemoveKnowledgeGraph } from '@/hooks/use-knowledge-request';
import { useCallback } from 'react';
import { useParams } from 'umi';

export function useDeleteKnowledgeGraph() {
  const { removeKnowledgeGraph, loading } = useRemoveKnowledgeGraph();
  const { navigateToDataset } = useNavigatePage();
  const { id } = useParams();

  const handleDeleteKnowledgeGraph = useCallback(async () => {
    const ret = await removeKnowledgeGraph();
    if (ret === 0 && id) {
      navigateToDataset(id)();
    }
  }, [id, navigateToDataset, removeKnowledgeGraph]);

  return { handleDeleteKnowledgeGraph, loading };
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataset/knowledge-graph/use-delete-graph.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useDeleteKnowledgeGraph
**Imports** (4): @/hooks/logic-hooks/navigate-hooks, @/hooks/use-knowledge-request, react, umi

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/logic-hooks/navigate-hooks`
- `@/hooks/use-knowledge-request`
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

- Potential test files: `web/src/pages/dataset/knowledge-graph/use-delete-graph.ts`, `web/src/pages/dataset/knowledge-graph/use-delete-graph.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [use-delete-graph.ts_kw.md](./use-delete-graph.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.493260*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
