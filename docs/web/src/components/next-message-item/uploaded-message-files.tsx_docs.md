# Documentation: uploaded-message-files.tsx

**Path**: `web/src/components/next-message-item/uploaded-message-files.tsx`  
**Lines**: 68  
**Size**: 1929 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { IDocumentInfo } from '@/interfaces/database/document';
import { getExtension } from '@/utils/document-util';
import { formatBytes } from '@/utils/file-util';
import { memo } from 'react';
import FileIcon from '../file-icon';
import NewDocumentLink from '../new-document-link';
import SvgIcon from '../svg-icon';

interface IProps {
  files?: File[] | IDocumentInfo[];
}

type NameWidgetType = {
  name: string;
  size: number;
  id?: string;
};
function NameWidget({ name, size, id }: NameWidgetType) {
  return (
    <div className="text-xs max-w-20">
      {id ? (
        <NewDocumentLink documentId={id} documentName={name} prefix="document">
          {name}
        </NewDocumentLink>
      ) : (
        <div className="truncate">{name}</div>
      )}
      <p className="text-text-secondary pt-1">{formatBytes(size)}</p>
    </div>
  );
}
export function InnerUploadedMessageFiles({ files = [] }: IProps) {
  return (
    <section className="flex gap-2 pt-2">
      {files?.map((file, idx) => {
        const name = file.name;
        const isFile = file instanceof File;

        return (
          <div key={idx} className="flex gap-1 border rounded-md p-1.5">
            {!isFile ? (
              <FileIcon id={file.id} name={name}></FileIcon>
            ) : file.type.startsWith('image/') ? (
              <img
                src={URL.createObjectURL(file)}
                alt={name}
                className="size-10 object-cover"
              />
            ) : (
              <SvgIcon
                name={`file-icon/${getExtension(name)}`}
                width={24}
              ></SvgIcon>
            )}
            <NameWidget
              name={name}
              size={file.size}
              id={isFile ? undefined : file.id}
            ></NameWidget>
          </div>
        );
      })}
    </section>
  );
}

export const UploadedMessageFiles = memo(InnerUploadedMessageFiles);

```

## Overview

**Imports** (7 total):
```typescript
import { IDocumentInfo } from '@/interfaces/database/document';
import { getExtension } from '@/utils/document-util';
import { formatBytes } from '@/utils/file-util';
import { memo } from 'react';
import FileIcon from '../file-icon';
import NewDocumentLink from '../new-document-link';
import SvgIcon from '../svg-icon';
```

**Interfaces** (1): IProps

**Type Definitions** (1): NameWidgetType

**Functions/Constants** (5): NameWidget, InnerUploadedMessageFiles, name, isFile, UploadedMessageFiles


## Detailed Component Walkthrough

### `NameWidget`
**Type**: Function/Component
**Parameters**: `{ name, size, id }: NameWidgetType`

### `InnerUploadedMessageFiles`
**Type**: Function/Component
**Parameters**: `{ files = [] }: IProps`


## Dependencies and Relationships

**External Dependencies** (4): @/interfaces/database/document, @/utils/document-util, @/utils/file-util, react
**Relative Imports** (3): ../file-icon, ../new-document-link, ../svg-icon

**Related Files in `web/src/components/next-message-item/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_uploaded-message-files.tsx`, `uploaded-message-files_test.tsx`