# Documentation: video-preview.tsx

**Path**: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview/video-preview.tsx`  
**Lines**: 75  
**Size**: 1849 bytes  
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

interface VideoPreviewerProps {
  className?: string;
  url: string;
}

export const VideoPreviewer: React.FC<VideoPreviewerProps> = ({
  className,
  url,
}) => {
  // const url = useGetDocumentUrl();
  const [videoSrc, setVideoSrc] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(true);

  const fetchVideo = useCallback(async () => {
    setIsLoading(true);
    const res = await request(url, {
      method: 'GET',
      responseType: 'blob',
      onError: () => {
        message.error('Failed to load video');
        setIsLoading(false);
      },
    });
    const objectUrl = URL.createObjectURL(res.data);
    setVideoSrc(objectUrl);
    setIsLoading(false);
  }, [url]);

  useEffect(() => {
    if (url) {
      fetchVideo();
    }
  }, [url, fetchVideo]);

  useEffect(() => {
    return () => {
      if (videoSrc) {
        URL.revokeObjectURL(videoSrc);
      }
    };
  }, [videoSrc]);

  return (
    <div
      className={classNames(
        'relative w-full h-full p-4 bg-background-paper border border-border-normal rounded-md video-previewer',
        className,
      )}
    >
      {isLoading && (
        <div className="absolute inset-0 flex items-center justify-center">
          <Spin />
        </div>
      )}

      {!isLoading && videoSrc && (
        <div className="max-h-[80vh] overflow-auto p-2">
          <video
            src={videoSrc}
            controls
            className="w-full h-auto max-w-full object-contain"
            onLoadedData={() => URL.revokeObjectURL(videoSrc!)}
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

**Interfaces** (1): VideoPreviewerProps

**React Components** (1): VideoPreviewer

**Functions/Constants** (5): VideoPreviewer, url, fetchVideo, res, objectUrl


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

**Test files**: Look for `test_video-preview.tsx`, `video-preview_test.tsx`