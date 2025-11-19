# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/document-viewer/pdf/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,572 bytes (1.54 KB)
- **Lines**: 56
- **Words**: 121
- **Characters**: 1,572
- **Last Modified**: 2025-11-19T02:13:24.761588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Authorization } from '@/constants/authorization';
import { getAuthorization } from '@/utils/authorization-util';
import { Skeleton } from 'antd';
import { PdfHighlighter, PdfLoader } from 'react-pdf-highlighter';
import FileError from '../file-error';
import { useCatchError } from '../hooks';
type PdfLoaderProps = React.ComponentProps<typeof PdfLoader> & {
  httpHeaders?: Record<string, string>;
};

const Loader = PdfLoader as React.ComponentType<PdfLoaderProps>;

interface IProps {
  url: string;
}

const PdfPreviewer = ({ url }: IProps) => {
  const { error } = useCatchError(url);
  const resetHash = () => {};
  const httpHeaders = {
    [Authorization]: getAuthorization(),
  };
  return (
    <div style={{ width: '100%', height: '100%' }}>
      <Loader
        url={url}
        httpHeaders={httpHeaders}
        beforeLoad={<Skeleton active />}
        workerSrc="/pdfjs-dist/pdf.worker.min.js"
        errorMessage={<FileError>{error}</FileError>}
        onError={(e) => {
          console.warn(e);
        }}
      >
        {(pdfDocument) => {
          return (
            <PdfHighlighter
              pdfDocument={pdfDocument}
              enableAreaSelection={(event) => event.altKey}
              onScrollChange={resetHash}
              scrollRef={() => {}}
              onSelectionFinished={() => null}
              highlightTransform={() => {
                return <div></div>;
              }}
              highlights={[]}
            />
          );
        }}
      </Loader>
    </div>
  );
};

export default PdfPreviewer;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/document-viewer/pdf/index.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): PdfPreviewer
**Imports** (6): @/constants/authorization, @/utils/authorization-util, antd, react-pdf-highlighter, ../file-error, ../hooks

## Detailed Component Breakdown

### Component/Function: `Loader`

### Component/Function: `PdfPreviewer`


## Dependencies & Imports

- `../file-error`
- `../hooks`
- `@/constants/authorization`
- `@/utils/authorization-util`
- `antd`
- `react-pdf-highlighter`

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

- Potential test files: `web/src/pages/document-viewer/pdf/index.tsx`, `web/src/pages/document-viewer/pdf/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.577113*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
