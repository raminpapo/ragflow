# Documentation: index.tsx

**Path**: `web/src/pages/user-setting/setting-api/index.tsx`  
**Lines**: 14  
**Size**: 308 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import ApiContent from '@/components/api-service/chat-overview-modal/api-content';

import styles from './index.less';

const ApiPage = () => {
  return (
    <div className={styles.apiWrapper}>
      <ApiContent idKey="dialogId" hideChatPreviewCard></ApiContent>
    </div>
  );
};

export default ApiPage;

```

## Overview

**Imports** (2 total):
```typescript
import ApiContent from '@/components/api-service/chat-overview-modal/api-content';
import styles from './index.less';
```

**Functions/Constants** (1): ApiPage


## Detailed Component Walkthrough

### `ApiPage`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): @/components/api-service/chat-overview-modal/api-content
**Relative Imports** (1): ./index.less

**Related Files in `web/src/pages/user-setting/setting-api/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`