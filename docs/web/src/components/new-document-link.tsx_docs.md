# Documentation: new-document-link.tsx

**Path**: `web/src/components/new-document-link.tsx`  
**Lines**: 52  
**Size**: 1083 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (2 total):
```typescript
import {
import React from 'react';
```

**Interfaces** (1): IProps

**Functions/Constants** (2): NewDocumentLink, extension


## Detailed Component Walkthrough

### `NewDocumentLink`
**Type**: Function/Component
**Parameters**: `{
  children,
  link,
  preventDefault = false,
  color = 'rgb(15, 79, 170`


## Dependencies and Relationships

**External Dependencies** (1): react

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_new-document-link.tsx`, `new-document-link_test.tsx`