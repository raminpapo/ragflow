# File Documentation: doc-preview.tsx

## File Metadata
- **Path**: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview/doc-preview.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,881 bytes (1.84 KB)
- **Lines**: 71
- **Words**: 184
- **Characters**: 1,881
- **Last Modified**: 2025-11-19T02:13:24.704587
- **Extension**: `.tsx`

## Original Source

```tsx
import message from '@/components/ui/message';
import { Spin } from '@/components/ui/spin';
import request from '@/utils/request';
import classNames from 'classnames';
import mammoth from 'mammoth';
import { useEffect, useState } from 'react';

interface DocPreviewerProps {
  className?: string;
  url: string;
}

export const DocPreviewer: React.FC<DocPreviewerProps> = ({
  className,
  url,
}) => {
  // const url = useGetDocumentUrl();
  const [htmlContent, setHtmlContent] = useState<string>('');
  const [loading, setLoading] = useState(false);
  const fetchDocument = async () => {
    setLoading(true);
    const res = await request(url, {
      method: 'GET',
      responseType: 'blob',
      onError: () => {
        message.error('Document parsing failed');
        console.error('Error loading document:', url);
      },
    });
    try {
      const arrayBuffer = await res.data.arrayBuffer();
      const result = await mammoth.convertToHtml(
        { arrayBuffer },
        { includeDefaultStyleMap: true },
      );

      const styledContent = result.value
        .replace(/<p>/g, '<p class="mb-2">')
        .replace(/<h(\d)>/g, '<h$1 class="font-semibold mt-4 mb-2">');

      setHtmlContent(styledContent);
    } catch (err) {
      message.error('Document parsing failed');
      console.error('Error parsing document:', err);
    }
    setLoading(false);
  };

  useEffect(() => {
    if (url) {
      fetchDocument();
    }
  }, [url]);
  return (
    <div
      className={classNames(
        'relative w-full h-full p-4 bg-background-paper border border-border-normal rounded-md',
        className,
      )}
    >
      {loading && (
        <div className="absolute inset-0 flex items-center justify-center">
          <Spin />
        </div>
      )}

      {!loading && <div dangerouslySetInnerHTML={{ __html: htmlContent }} />}
    </div>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview/doc-preview.tsx`.

## Structure Analysis

**Exports** (1): DocPreviewer
**Imports** (6): @/components/ui/message, @/components/ui/spin, @/utils/request, classnames, mammoth, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/ui/message`
- `@/components/ui/spin`
- `@/utils/request`
- `classnames`
- `mammoth`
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

- Potential test files: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview/doc-preview.tsx`, `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview/doc-preview.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [doc-preview.tsx_kw.md](./doc-preview.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.992421*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
