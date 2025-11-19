# Documentation: index.tsx

**Path**: `web/src/pages/document-viewer/docx/index.tsx`  
**Lines**: 26  
**Size**: 584 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { Spin } from 'antd';
import FileError from '../file-error';

import { useFetchDocx } from '../hooks';
import styles from './index.less';

const Docx = ({ filePath }: { filePath: string }) => {
  const { succeed, containerRef, error } = useFetchDocx(filePath);

  return (
    <>
      {succeed ? (
        <section className={styles.docxViewerWrapper}>
          <div id="docx" ref={containerRef} className={styles.box}>
            <Spin />
          </div>
        </section>
      ) : (
        <FileError>{error}</FileError>
      )}
    </>
  );
};

export default Docx;

```

## Overview

**Imports** (4 total):
```typescript
import { Spin } from 'antd';
import FileError from '../file-error';
import { useFetchDocx } from '../hooks';
import styles from './index.less';
```

**Functions/Constants** (1): Docx


## Detailed Component Walkthrough

### `Docx`
**Type**: Function/Component
**Parameters**: `{ filePath }: { filePath: string }`


## Dependencies and Relationships

**External Dependencies** (1): antd
**Relative Imports** (3): ../file-error, ../hooks, ./index.less

**Related Files in `web/src/pages/document-viewer/docx/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`