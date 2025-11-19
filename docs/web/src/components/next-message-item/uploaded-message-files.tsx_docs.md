# File Documentation: uploaded-message-files.tsx

## File Metadata
- **Path**: `web/src/components/next-message-item/uploaded-message-files.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,929 bytes (1.88 KB)
- **Lines**: 68
- **Words**: 183
- **Characters**: 1,929
- **Last Modified**: 2025-11-19T02:13:24.448584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/next-message-item/uploaded-message-files.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): InnerUploadedMessageFiles, UploadedMessageFiles
**Imports** (7): @/interfaces/database/document, @/utils/document-util, @/utils/file-util, react, ../file-icon, ../new-document-link, ../svg-icon

## Detailed Component Breakdown

### Component/Function: `NameWidget`

### Component/Function: `InnerUploadedMessageFiles`

### Component/Function: `UploadedMessageFiles`


## Dependencies & Imports

- `../file-icon`
- `../new-document-link`
- `../svg-icon`
- `@/interfaces/database/document`
- `@/utils/document-util`
- `@/utils/file-util`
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

- Potential test files: `web/src/components/next-message-item/uploaded-message-files.tsx`, `web/src/components/next-message-item/uploaded-message-files.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [uploaded-message-files.tsx_kw.md](./uploaded-message-files.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.364035*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
