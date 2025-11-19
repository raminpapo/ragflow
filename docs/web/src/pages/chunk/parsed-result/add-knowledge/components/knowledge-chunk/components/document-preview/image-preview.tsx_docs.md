# Documentation: image-preview.tsx

**Path**: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview/image-preview.tsx`  
**Lines**: 75  
**Size**: 1846 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import message from '@/components/ui/message';
import { Spin } from '@/components/ui/spin';
import request from '@/utils/request';
import classNames from 'classnames';
import { useCallback, useEffect, useState } from 'react';

interface ImagePreviewerProps {
  className?: string;
  url: string;
}

export const ImagePreviewer: React.FC<ImagePreviewerProps> = ({
  className,
  url,
}) => {
  // const url = useGetDocumentUrl();
  const [imageSrc, setImageSrc] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(true);

  const fetchImage = useCallback(async () => {
    setIsLoading(true);
    const res = await request(url, {
      method: 'GET',
      responseType: 'blob',
      onError: () => {
        message.error('Failed to load image');
        setIsLoading(false);
      },
    });
    const objectUrl = URL.createObjectURL(res.data);
    setImageSrc(objectUrl);
    setIsLoading(false);
  }, [url]);

  useEffect(() => {
    if (url) {
      fetchImage();
    }
  }, [url, fetchImage]);

  useEffect(() => {
    return () => {
      if (imageSrc) {
        URL.revokeObjectURL(imageSrc);
      }
    };
  }, [imageSrc]);

  return (
    <div
      className={classNames(
        'relative w-full h-full p-4 bg-background-paper border border-border-normal rounded-md image-previewer',
        className,
      )}
    >
      {isLoading && (
        <div className="absolute inset-0 flex items-center justify-center">
          <Spin />
        </div>
      )}

      {!isLoading && imageSrc && (
        <div className="max-h-[80vh] overflow-auto p-2">
          <img
            src={imageSrc}
            alt={'image'}
            className="w-full h-auto max-w-full object-contain"
            onLoad={() => URL.revokeObjectURL(imageSrc!)}
          />
        </div>
      )}
    </div>
  );
};

```

## Overview

**Imports** (5 total):
```typescript
import message from '@/components/ui/message';
import { Spin } from '@/components/ui/spin';
import request from '@/utils/request';
import classNames from 'classnames';
import { useCallback, useEffect, useState } from 'react';
```

**Interfaces** (1): ImagePreviewerProps

**React Components** (1): ImagePreviewer

**Functions/Constants** (5): ImagePreviewer, url, fetchImage, res, objectUrl


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (5): @/components/ui/message, @/components/ui/spin, @/utils/request, classnames, react

**Related Files in `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_image-preview.tsx`, `image-preview_test.tsx`