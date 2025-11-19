# File Documentation: preview.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-chunk/components/document-preview/preview.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,436 bytes (3.36 KB)
- **Lines**: 122
- **Words**: 229
- **Characters**: 3,436
- **Last Modified**: 2025-11-19T02:13:24.523585
- **Extension**: `.tsx`

## Original Source

```tsx
import { Skeleton } from 'antd';
import { memo, useEffect, useRef } from 'react';
import {
  AreaHighlight,
  Highlight,
  IHighlight,
  PdfHighlighter,
  PdfLoader,
  Popup,
} from 'react-pdf-highlighter';
import { useGetDocumentUrl } from './hooks';

import { useCatchDocumentError } from '@/components/pdf-previewer/hooks';
import FileError from '@/pages/document-viewer/file-error';
import styles from './index.less';

interface IProps {
  highlights: IHighlight[];
  setWidthAndHeight: (width: number, height: number) => void;
}
const HighlightPopup = ({
  comment,
}: {
  comment: { text: string; emoji: string };
}) =>
  comment.text ? (
    <div className="Highlight__popup">
      {comment.emoji} {comment.text}
    </div>
  ) : null;

// TODO: merge with DocumentPreviewer
const Preview = ({ highlights: state, setWidthAndHeight }: IProps) => {
  const url = useGetDocumentUrl();

  const ref = useRef<(highlight: IHighlight) => void>(() => {});
  const error = useCatchDocumentError(url);

  const resetHash = () => {};

  useEffect(() => {
    if (state.length > 0) {
      ref?.current(state[0]);
    }
  }, [state]);

  return (
    <div className={styles.documentContainer}>
      <PdfLoader
        url={url}
        beforeLoad={<Skeleton active />}
        workerSrc="/pdfjs-dist/pdf.worker.min.js"
        errorMessage={<FileError>{error}</FileError>}
      >
        {(pdfDocument) => {
          pdfDocument.getPage(1).then((page) => {
            const viewport = page.getViewport({ scale: 1 });
            const width = viewport.width;
            const height = viewport.height;
            setWidthAndHeight(width, height);
          });

          return (
            <PdfHighlighter
              pdfDocument={pdfDocument}
              enableAreaSelection={(event) => event.altKey}
              onScrollChange={resetHash}
              scrollRef={(scrollTo) => {
                ref.current = scrollTo;
              }}
              onSelectionFinished={() => null}
              highlightTransform={(
                highlight,
                index,
                setTip,
                hideTip,
                viewportToScaled,
                screenshot,
                isScrolledTo,
              ) => {
                const isTextHighlight = !Boolean(
                  highlight.content && highlight.content.image,
                );

                const component = isTextHighlight ? (
                  <Highlight
                    isScrolledTo={isScrolledTo}
                    position={highlight.position}
                    comment={highlight.comment}
                  />
                ) : (
                  <AreaHighlight
                    isScrolledTo={isScrolledTo}
                    highlight={highlight}
                    onChange={() => {}}
                  />
                );

                return (
                  <Popup
                    popupContent={<HighlightPopup {...highlight} />}
                    onMouseOver={(popupContent) =>
                      setTip(highlight, () => popupContent)
                    }
                    onMouseOut={hideTip}
                    key={index}
                  >
                    {component}
                  </Popup>
                );
              }}
              highlights={state}
            />
          );
        }}
      </PdfLoader>
    </div>
  );
};

export default memo(Preview);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-chunk/components/document-preview/preview.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (6): antd, react, ./hooks, @/components/pdf-previewer/hooks, @/pages/document-viewer/file-error, ./index.less

## Detailed Component Breakdown

### Component/Function: `HighlightPopup`

### Component/Function: `Preview`


## Dependencies & Imports

- `./hooks`
- `./index.less`
- `@/components/pdf-previewer/hooks`
- `@/pages/document-viewer/file-error`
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

📝 **Note**: Contains TODO/FIXME comments indicating pending work.

## Related Files

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-chunk/components/document-preview/preview.tsx`, `web/src/pages/add-knowledge/components/knowledge-chunk/components/document-preview/preview.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

17 keywords identified. See [preview.tsx_kw.md](./preview.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.281205*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
