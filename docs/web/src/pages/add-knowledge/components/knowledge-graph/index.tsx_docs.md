# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-graph/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,045 bytes (1.02 KB)
- **Lines**: 32
- **Words**: 97
- **Characters**: 1,045
- **Last Modified**: 2025-11-19T02:13:24.535585
- **Extension**: `.tsx`

## Original Source

```tsx
import { ConfirmDeleteDialog } from '@/components/confirm-delete-dialog';
import { Button } from '@/components/ui/button';
import { useFetchKnowledgeGraph } from '@/hooks/knowledge-hooks';
import { Trash2 } from 'lucide-react';
import React from 'react';
import { useTranslation } from 'react-i18next';
import ForceGraph from './force-graph';
import { useDeleteKnowledgeGraph } from './use-delete-graph';

const KnowledgeGraph: React.FC = () => {
  const { data } = useFetchKnowledgeGraph();
  const { t } = useTranslation();
  const { handleDeleteKnowledgeGraph } = useDeleteKnowledgeGraph();

  return (
    <section className={'w-full h-full relative'}>
      <ConfirmDeleteDialog onOk={handleDeleteKnowledgeGraph}>
        <Button
          variant="outline"
          size={'sm'}
          className="absolute right-0 top-0 z-50"
        >
          <Trash2 /> {t('common.delete')}
        </Button>
      </ConfirmDeleteDialog>
      <ForceGraph data={data?.graph} show></ForceGraph>
    </section>
  );
};

export default KnowledgeGraph;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-graph/index.tsx`.

## Structure Analysis

**Exports** (1): KnowledgeGraph
**Imports** (8): @/components/confirm-delete-dialog, @/components/ui/button, @/hooks/knowledge-hooks, lucide-react, react, react-i18next, ./force-graph, ./use-delete-graph

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./force-graph`
- `./use-delete-graph`
- `@/components/confirm-delete-dialog`
- `@/components/ui/button`
- `@/hooks/knowledge-hooks`
- `lucide-react`
- `react-i18next`
- `react`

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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-graph/index.tsx`, `web/src/pages/add-knowledge/components/knowledge-graph/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.371839*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
