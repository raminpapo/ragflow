# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/layouts/components/user/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 617 bytes (0.60 KB)
- **Lines**: 29
- **Words**: 60
- **Characters**: 617
- **Last Modified**: 2025-11-19T02:13:24.503585
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/layouts/components/user/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): App
**Imports** (5): @/hooks/user-setting-hooks, antd, react, umi, ../../index.less

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../index.less`
- `@/hooks/user-setting-hooks`
- `antd`
- `react`
- `umi`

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

- Potential test files: `web/src/layouts/components/user/index.tsx`, `web/src/layouts/components/user/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.034182*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
