# Documentation: knowledge-cell.tsx

**Path**: `web/src/pages/files/knowledge-cell.tsx`  
**Lines**: 43  
**Size**: 1139 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (6 total):
```typescript
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import {
import { IFile } from '@/interfaces/database/file-manager';
import { Ellipsis } from 'lucide-react';
import { useCallback } from 'react';
```

**Functions/Constants** (2): KnowledgeCell, renderBadges


## Detailed Component Walkthrough

### `KnowledgeCell`
**Type**: Function/Component
**Parameters**: `{ value }: { value: IFile['kbs_info'] }`


## Dependencies and Relationships

**External Dependencies** (5): @/components/ui/badge, @/components/ui/button, @/interfaces/database/file-manager, lucide-react, react

**Related Files in `web/src/pages/files/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_knowledge-cell.tsx`, `knowledge-cell_test.tsx`