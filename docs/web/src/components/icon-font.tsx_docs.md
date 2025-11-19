# Documentation: icon-font.tsx

**Path**: `web/src/components/icon-font.tsx`  
**Lines**: 48  
**Size**: 1044 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { FileIconMap } from '@/constants/file';
import { cn } from '@/lib/utils';
import { getExtension } from '@/utils/document-util';

type IconFontType = {
  name: string;

  className?: string;
};

export const IconFont = ({ name, className }: IconFontType) => (
  <svg className={cn('size-4', className)}>
    <use xlinkHref={`#icon-${name}`} />
  </svg>
);

export function IconFontFill({
  name,
  className,
  isFill = true,
}: IconFontType & { isFill?: boolean }) {
  return (
    <span className={cn('size-4', className)}>
      <svg
        className={cn('size-4', className)}
        style={{ fill: isFill ? 'currentColor' : '' }}
      >
        <use xlinkHref={`#icon-${name}`} />
      </svg>
    </span>
  );
}

export function FileIcon({
  name,
  className,
  type,
}: IconFontType & { type?: string }) {
  const isFolder = type === 'folder';
  return (
    <span className={cn('size-4', className)}>
      <IconFont
        name={isFolder ? 'file-sub' : FileIconMap[getExtension(name)]}
      ></IconFont>
    </span>
  );
}

```

## Overview

**Imports** (3 total):
```typescript
import { FileIconMap } from '@/constants/file';
import { cn } from '@/lib/utils';
import { getExtension } from '@/utils/document-util';
```

**Type Definitions** (1): IconFontType

**Functions/Constants** (4): IconFont, IconFontFill, FileIcon, isFolder


## Detailed Component Walkthrough

### `IconFont`
**Type**: Function/Component
**Parameters**: `{ name, className }: IconFontType`

### `IconFontFill`
**Type**: Function/Component
**Parameters**: `{
  name,
  className,
  isFill = true,
}: IconFontType & { isFill?: boolean }`

### `FileIcon`
**Type**: Function/Component
**Parameters**: `{
  name,
  className,
  type,
}: IconFontType & { type?: string }`


## Dependencies and Relationships

**External Dependencies** (3): @/constants/file, @/lib/utils, @/utils/document-util

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_icon-font.tsx`, `icon-font_test.tsx`