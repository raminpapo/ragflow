# Documentation: index.tsx

**Path**: `web/src/pages/document-viewer/file-error/index.tsx`  
**Lines**: 20  
**Size**: 500 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { Alert, Flex } from 'antd';

import { useTranslate } from '@/hooks/common-hooks';
import React from 'react';
import styles from './index.less';

const FileError = ({ children }: React.PropsWithChildren) => {
  const { t } = useTranslate('fileManager');
  return (
    <Flex align="center" justify="center" className={styles.errorWrapper}>
      <Alert
        type="error"
        message={<h2>{children || t('fileError')}</h2>}
      ></Alert>
    </Flex>
  );
};

export default FileError;

```

## Overview

**Imports** (4 total):
```typescript
import { Alert, Flex } from 'antd';
import { useTranslate } from '@/hooks/common-hooks';
import React from 'react';
import styles from './index.less';
```

**Functions/Constants** (1): FileError


## Detailed Component Walkthrough

### `FileError`
**Type**: Function/Component
**Parameters**: `{ children }: React.PropsWithChildren`


## Dependencies and Relationships

**External Dependencies** (3): antd, @/hooks/common-hooks, react
**Relative Imports** (1): ./index.less

**Related Files in `web/src/pages/document-viewer/file-error/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`