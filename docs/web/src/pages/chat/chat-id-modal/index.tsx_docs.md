# Documentation: index.tsx

**Path**: `web/src/pages/chat/chat-id-modal/index.tsx`  
**Lines**: 39  
**Size**: 949 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { IModalProps } from '@/interfaces/common';
import { Modal, Typography } from 'antd';

import styles from './index.less';

const { Paragraph, Link } = Typography;

const ChatIdModal = ({
  visible,
  hideModal,
  id,
}: IModalProps<any> & { id: string; name?: string; idKey: string }) => {
  const { t } = useTranslate('chat');

  return (
    <Modal
      title={t('overview')}
      open={visible}
      onCancel={hideModal}
      cancelButtonProps={{ style: { display: 'none' } }}
      onOk={hideModal}
      okText={t('close', { keyPrefix: 'common' })}
    >
      <Paragraph copyable={{ text: id }} className={styles.id}>
        {id}
      </Paragraph>
      <Link
        href="https://ragflow.io/docs/dev/http_api_reference#create-session-with-chat-assistant"
        target="_blank"
      >
        {t('howUseId')}
      </Link>
    </Modal>
  );
};

export default ChatIdModal;

```

## Overview

**Imports** (4 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { IModalProps } from '@/interfaces/common';
import { Modal, Typography } from 'antd';
import styles from './index.less';
```

**Functions/Constants** (1): ChatIdModal


## Detailed Component Walkthrough

### `ChatIdModal`
**Type**: Function/Component
**Parameters**: `{
  visible,
  hideModal,
  id,
}: IModalProps<any> & { id: string; name?: string; idKey: string }`


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/common-hooks, @/interfaces/common, antd
**Relative Imports** (1): ./index.less

**Related Files in `web/src/pages/chat/chat-id-modal/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`