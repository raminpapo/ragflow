# File Documentation: reference-document-list.tsx

## File Metadata
- **Path**: `web/src/components/next-message-item/reference-document-list.tsx`
- **Type**: TypeScript React Component
- **Size**: 886 bytes (0.87 KB)
- **Lines**: 28
- **Words**: 84
- **Characters**: 886
- **Last Modified**: 2025-11-19T02:13:24.448584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/next-message-item/reference-document-list.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ReferenceDocumentList
**Imports** (4): @/components/ui/card, @/interfaces/database/chat, ../file-icon, ../new-document-link

## Detailed Component Breakdown

### Component/Function: `ReferenceDocumentList`


## Dependencies & Imports

- `../file-icon`
- `../new-document-link`
- `@/components/ui/card`
- `@/interfaces/database/chat`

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

- Potential test files: `web/src/components/next-message-item/reference-document-list.tsx`, `web/src/components/next-message-item/reference-document-list.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [reference-document-list.tsx_kw.md](./reference-document-list.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.360452*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
