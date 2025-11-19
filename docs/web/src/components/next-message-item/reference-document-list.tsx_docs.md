# Documentation: reference-document-list.tsx

**Path**: `web/src/components/next-message-item/reference-document-list.tsx`  
**Lines**: 28  
**Size**: 886 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Card, CardContent } from '@/components/ui/card';
import { Docagg } from '@/interfaces/database/chat';
import FileIcon from '../file-icon';
import NewDocumentLink from '../new-document-link';

export function ReferenceDocumentList({ list }: { list: Docagg[] }) {
  return (
    <section className="flex gap-3 flex-wrap">
      {list.map((item) => (
        <Card key={item.doc_id}>
          <CardContent className="p-2 space-x-2">
            <FileIcon id={item.doc_id} name={item.doc_name}></FileIcon>
            <NewDocumentLink
              documentId={item.doc_id}
              documentName={item.doc_name}
              prefix="document"
              link={item.url}
              className="text-text-sub-title-invert"
            >
              {item.doc_name}
            </NewDocumentLink>
          </CardContent>
        </Card>
      ))}
    </section>
  );
}

```

## Overview

**Imports** (4 total):
```typescript
import { Card, CardContent } from '@/components/ui/card';
import { Docagg } from '@/interfaces/database/chat';
import FileIcon from '../file-icon';
import NewDocumentLink from '../new-document-link';
```

**Functions/Constants** (1): ReferenceDocumentList


## Detailed Component Walkthrough

### `ReferenceDocumentList`
**Type**: Function/Component
**Parameters**: `{ list }: { list: Docagg[] }`


## Dependencies and Relationships

**External Dependencies** (2): @/components/ui/card, @/interfaces/database/chat
**Relative Imports** (2): ../file-icon, ../new-document-link

**Related Files in `web/src/components/next-message-item/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_reference-document-list.tsx`, `reference-document-list_test.tsx`