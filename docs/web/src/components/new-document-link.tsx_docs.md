# File Documentation: new-document-link.tsx

## File Metadata
- **Path**: `web/src/components/new-document-link.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,083 bytes (1.06 KB)
- **Lines**: 52
- **Words**: 93
- **Characters**: 1,083
- **Last Modified**: 2025-11-19T02:13:24.445584
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  getExtension,
  isSupportedPreviewDocumentType,
} from '@/utils/document-util';
import React from 'react';

interface IProps extends React.PropsWithChildren {
  link?: string;
  preventDefault?: boolean;
  color?: string;
  documentName: string;
  documentId?: string;
  prefix?: string;
  className?: string;
}

const NewDocumentLink = ({
  children,
  link,
  preventDefault = false,
  color = 'rgb(15, 79, 170)',
  documentId,
  documentName,
  prefix = 'file',
  className,
}: IProps) => {
  let nextLink = link;
  const extension = getExtension(documentName);
  if (!link) {
    nextLink = `/document/${documentId}?ext=${extension}&prefix=${prefix}`;
  }

  return (
    <a
      target="_blank"
      onClick={
        !preventDefault || isSupportedPreviewDocumentType(extension)
          ? undefined
          : (e) => e.preventDefault()
      }
      href={nextLink}
      rel="noreferrer"
      style={{ color: className ? '' : color, wordBreak: 'break-all' }}
      className={className}
    >
      {children}
    </a>
  );
};

export default NewDocumentLink;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/new-document-link.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): NewDocumentLink
**Imports** (1): react

## Detailed Component Breakdown

### Component/Function: `NewDocumentLink`


## Dependencies & Imports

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

- Potential test files: `web/src/components/new-document-link.tsx`, `web/src/components/new-document-link.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [new-document-link.tsx_kw.md](./new-document-link.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.328584*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
