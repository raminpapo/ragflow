# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/document-viewer/image/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,046 bytes (1.02 KB)
- **Lines**: 44
- **Words**: 92
- **Characters**: 1,046
- **Last Modified**: 2025-11-19T02:13:24.759588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Image as AntImage } from 'antd';
import { useEffect, useState } from 'react';

import { Authorization } from '@/constants/authorization';
import { getAuthorization } from '@/utils/authorization-util';

interface ImageProps {
  src: string;
  preview?: boolean;
}

const Image = ({ src, preview = false }: ImageProps) => {
  const [imageSrc, setImageSrc] = useState<string>('');

  useEffect(() => {
    const loadImage = async () => {
      try {
        const response = await fetch(src, {
          headers: {
            [Authorization]: getAuthorization(),
          },
        });
        const blob = await response.blob();
        const objectUrl = URL.createObjectURL(blob);
        setImageSrc(objectUrl);
      } catch (error) {
        console.error('Failed to load image:', error);
      }
    };

    loadImage();

    return () => {
      if (imageSrc) {
        URL.revokeObjectURL(imageSrc);
      }
    };
  }, [src]);

  return imageSrc ? <AntImage src={imageSrc} preview={preview} /> : null;
};

export default Image;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/document-viewer/image/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): Image
**Imports** (4): antd, react, @/constants/authorization, @/utils/authorization-util

## Detailed Component Breakdown

### Component/Function: `Image`


## Dependencies & Imports

- `@/constants/authorization`
- `@/utils/authorization-util`
- `antd`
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

- Potential test files: `web/src/pages/document-viewer/image/index.tsx`, `web/src/pages/document-viewer/image/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.566148*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
