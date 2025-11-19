# Documentation: index.tsx

**Path**: `web/src/pages/chat/share/index.tsx`  
**Lines**: 14  
**Size**: 238 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import ChatContainer from './large';

import styles from './index.less';

const SharedChat = () => {
  return (
    <div className={styles.chatWrapper}>
      <ChatContainer></ChatContainer>
    </div>
  );
};

export default SharedChat;

```

## Overview

**Imports** (2 total):
```typescript
import ChatContainer from './large';
import styles from './index.less';
```

**Functions/Constants** (1): SharedChat


## Detailed Component Walkthrough

### `SharedChat`
**Type**: Function/Component


## Dependencies and Relationships

**Relative Imports** (2): ./large, ./index.less

**Related Files in `web/src/pages/chat/share/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`