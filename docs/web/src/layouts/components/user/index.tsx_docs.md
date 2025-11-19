# Documentation: index.tsx

**Path**: `web/src/layouts/components/user/index.tsx`  
**Lines**: 29  
**Size**: 617 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useFetchUserInfo } from '@/hooks/user-setting-hooks';
import { Avatar } from 'antd';
import React from 'react';
import { history } from 'umi';

import styles from '../../index.less';

const App: React.FC = () => {
  const { data: userInfo } = useFetchUserInfo();

  const toSetting = () => {
    history.push('/user-setting');
  };

  return (
    <Avatar
      size={32}
      onClick={toSetting}
      className={styles.clickAvailable}
      src={
        userInfo.avatar ??
        'https://zos.alipayobjects.com/rmsportal/jkjgkEfvpUPVyRjUImniVslZfWPnJuuZ.png'
      }
    />
  );
};

export default App;

```

## Overview

**Imports** (5 total):
```typescript
import { useFetchUserInfo } from '@/hooks/user-setting-hooks';
import { Avatar } from 'antd';
import React from 'react';
import { history } from 'umi';
import styles from '../../index.less';
```

**React Components** (1): App

**Functions/Constants** (2): App, toSetting


## Detailed Component Walkthrough

### `toSetting`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/user-setting-hooks, antd, react, umi
**Relative Imports** (1): ../../index.less

**Related Files in `web/src/layouts/components/user/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`