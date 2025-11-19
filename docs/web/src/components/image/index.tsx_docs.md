# Documentation: index.tsx

**Path**: `web/src/components/image/index.tsx`  
**Lines**: 36  
**Size**: 844 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (3 total):
```typescript
import { api_host } from '@/utils/api';
import classNames from 'classnames';
import { Popover, PopoverContent, PopoverTrigger } from '../ui/popover';
```

**Interfaces** (1): IImage

**Functions/Constants** (2): Image, ImageWithPopover


## Detailed Component Walkthrough

### `Image`
**Type**: Function/Component
**Parameters**: `{ id, className, ...props }: IImage`

### `ImageWithPopover`
**Type**: Function/Component
**Parameters**: `{ id }: { id: string }`


## Dependencies and Relationships

**External Dependencies** (2): @/utils/api, classnames
**Relative Imports** (1): ../ui/popover

**Related Files in `web/src/components/image/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`