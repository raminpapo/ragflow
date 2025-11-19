# Documentation: index.tsx

**Path**: `web/src/pages/document-viewer/index.tsx`  
**Lines**: 48  
**Size**: 1451 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (12 total):
```typescript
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
```

**Interfaces** (1): returns

**Type Definitions** (1): for

**Functions/Constants** (4): DocumentViewer, ext, prefix, api


## Detailed Component Walkthrough

### `DocumentViewer`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (5): @/constants/common, @/utils/api, antd, umi, @/utils/file-util
**Relative Imports** (7): ./docx, ./excel, ./image, ./md, ./pdf, ./text, ./index.less

**Related Files in `web/src/pages/document-viewer/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`