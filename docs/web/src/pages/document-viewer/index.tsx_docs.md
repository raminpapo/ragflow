# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/document-viewer/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,451 bytes (1.42 KB)
- **Lines**: 48
- **Words**: 157
- **Characters**: 1,451
- **Last Modified**: 2025-11-19T02:13:24.760588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Images } from '@/constants/common';
import { api_host } from '@/utils/api';
import { Flex } from 'antd';
import { useParams, useSearchParams } from 'umi';
import Docx from './docx';
import Excel from './excel';
import Image from './image';
import Md from './md';
import Pdf from './pdf';
import Text from './text';

import { previewHtmlFile } from '@/utils/file-util';
import styles from './index.less';

// TODO: The interface returns an incorrect content-type for the SVG.

const DocumentViewer = () => {
  const { id: documentId } = useParams();
  const [currentQueryParameters] = useSearchParams();
  const ext = currentQueryParameters.get('ext');
  const prefix = currentQueryParameters.get('prefix');
  const api = `${api_host}/${prefix || 'file'}/get/${documentId}`;

  if (ext === 'html' && documentId) {
    previewHtmlFile(documentId);
    return;
  }

  return (
    <section className={styles.viewerWrapper}>
      {Images.includes(ext!) && (
        <Flex className={styles.image} align="center" justify="center">
          <Image src={api} preview={false}></Image>
        </Flex>
      )}
      {ext === 'md' && <Md filePath={api}></Md>}
      {ext === 'txt' && <Text filePath={api}></Text>}

      {ext === 'pdf' && <Pdf url={api}></Pdf>}
      {(ext === 'xlsx' || ext === 'xls') && <Excel filePath={api}></Excel>}

      {ext === 'docx' && <Docx filePath={api}></Docx>}
    </section>
  );
};

export default DocumentViewer;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/document-viewer/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): DocumentViewer
**Imports** (12): @/constants/common, @/utils/api, antd, umi, ./docx, ./excel, ./image, ./md, ./pdf, ./text, @/utils/file-util, ./index.less

## Detailed Component Breakdown

### Component/Function: `DocumentViewer`


## Dependencies & Imports

- `./docx`
- `./excel`
- `./image`
- `./index.less`
- `./md`
- `./pdf`
- `./text`
- `@/constants/common`
- `@/utils/api`
- `@/utils/file-util`
- `antd`
- `umi`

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

- Potential test files: `web/src/pages/document-viewer/index.tsx`, `web/src/pages/document-viewer/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.571469*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
