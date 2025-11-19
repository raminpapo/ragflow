# File Documentation: video-preview.tsx

## File Metadata
- **Path**: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview/video-preview.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,849 bytes (1.81 KB)
- **Lines**: 75
- **Words**: 173
- **Characters**: 1,849
- **Last Modified**: 2025-11-19T02:13:24.708587
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview/video-preview.tsx`.

## Structure Analysis

**Exports** (1): VideoPreviewer
**Imports** (5): @/components/ui/message, @/components/ui/spin, @/utils/request, classnames, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/ui/message`
- `@/components/ui/spin`
- `@/utils/request`
- `classnames`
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

- Potential test files: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview/video-preview.tsx`, `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview/video-preview.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [video-preview.tsx_kw.md](./video-preview.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.034330*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
