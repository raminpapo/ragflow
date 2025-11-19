# File Documentation: icon-font.tsx

## File Metadata
- **Path**: `web/src/components/icon-font.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,044 bytes (1.02 KB)
- **Lines**: 48
- **Words**: 102
- **Characters**: 1,044
- **Last Modified**: 2025-11-19T02:13:24.413584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/icon-font.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (3): IconFont, IconFontFill, FileIcon
**Imports** (3): @/constants/file, @/lib/utils, @/utils/document-util

## Detailed Component Breakdown

### Component/Function: `IconFont`

### Component/Function: `IconFontFill`

### Component/Function: `FileIcon`


## Dependencies & Imports

- `@/constants/file`
- `@/lib/utils`
- `@/utils/document-util`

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

- Potential test files: `web/src/components/icon-font.tsx`, `web/src/components/icon-font.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [icon-font.tsx_kw.md](./icon-font.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.072310*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
