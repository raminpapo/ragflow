# File Documentation: knowledge-cell.tsx

## File Metadata
- **Path**: `web/src/pages/files/knowledge-cell.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,139 bytes (1.11 KB)
- **Lines**: 43
- **Words**: 104
- **Characters**: 1,139
- **Last Modified**: 2025-11-19T02:13:24.769588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';

import {
  HoverCard,
  HoverCardContent,
  HoverCardTrigger,
} from '@/components/ui/hover-card';
import { IFile } from '@/interfaces/database/file-manager';
import { Ellipsis } from 'lucide-react';
import { useCallback } from 'react';

export function KnowledgeCell({ value }: { value: IFile['kbs_info'] }) {
  const renderBadges = useCallback((list: IFile['kbs_info'] = []) => {
    return list.map((x) => (
      <Badge key={x.kb_id} variant={'secondary'}>
        {x.kb_name}
      </Badge>
    ));
  }, []);

  return Array.isArray(value) ? (
    <section className="flex gap-2 items-center">
      {renderBadges(value?.slice(0, 2))}

      {value.length > 2 && (
        <HoverCard>
          <HoverCardTrigger>
            <Button variant={'ghost'} size={'sm'}>
              <Ellipsis />
            </Button>
          </HoverCardTrigger>
          <HoverCardContent className="flex gap-2 flex-wrap">
            {renderBadges(value)}
          </HoverCardContent>
        </HoverCard>
      )}
    </section>
  ) : (
    ''
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/files/knowledge-cell.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): KnowledgeCell
**Imports** (5): @/components/ui/badge, @/components/ui/button, @/interfaces/database/file-manager, lucide-react, react

## Detailed Component Breakdown

### Component/Function: `KnowledgeCell`


## Dependencies & Imports

- `@/components/ui/badge`
- `@/components/ui/button`
- `@/interfaces/database/file-manager`
- `lucide-react`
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

- Potential test files: `web/src/pages/files/knowledge-cell.tsx`, `web/src/pages/files/knowledge-cell.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [knowledge-cell.tsx_kw.md](./knowledge-cell.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.647341*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
