# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/components/image/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 844 bytes (0.82 KB)
- **Lines**: 36
- **Words**: 85
- **Characters**: 844
- **Last Modified**: 2025-11-19T02:13:24.414584
- **Extension**: `.tsx`

## Original Source

```tsx
import { api_host } from '@/utils/api';
import classNames from 'classnames';
import { Popover, PopoverContent, PopoverTrigger } from '../ui/popover';

interface IImage {
  id: string;
  className: string;
  onClick?(): void;
}

const Image = ({ id, className, ...props }: IImage) => {
  return (
    <img
      {...props}
      src={`${api_host}/document/image/${id}`}
      alt=""
      className={classNames('max-w-[45vw] max-h-[40wh] block', className)}
    />
  );
};

export default Image;

export const ImageWithPopover = ({ id }: { id: string }) => {
  return (
    <Popover>
      <PopoverTrigger>
        <Image id={id} className="max-h-[100px] inline-block"></Image>
      </PopoverTrigger>
      <PopoverContent>
        <Image id={id} className="max-w-[100px] object-contain"></Image>
      </PopoverContent>
    </Popover>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/image/index.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): Image, ImageWithPopover
**Imports** (3): @/utils/api, classnames, ../ui/popover

## Detailed Component Breakdown

### Component/Function: `Image`

### Component/Function: `ImageWithPopover`


## Dependencies & Imports

- `../ui/popover`
- `@/utils/api`
- `classnames`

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

- Potential test files: `web/src/components/image/index.tsx`, `web/src/components/image/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.074730*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
