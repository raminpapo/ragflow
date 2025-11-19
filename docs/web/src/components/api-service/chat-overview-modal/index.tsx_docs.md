# Documentation: index.tsx

**Path**: `web/src/components/api-service/chat-overview-modal/index.tsx`  
**Lines**: 32  
**Size**: 759 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { IModalProps } from '@/interfaces/common';
import { Modal } from 'antd';
import ApiContent from './api-content';

const ChatOverviewModal = ({
  visible,
  hideModal,
  id,
  idKey,
}: IModalProps<any> & { id: string; name?: string; idKey: string }) => {
  const { t } = useTranslate('chat');

  return (
    <>
      <Modal
        title={t('overview')}
        open={visible}
        onCancel={hideModal}
        cancelButtonProps={{ style: { display: 'none' } }}
        onOk={hideModal}
        width={'100vw'}
        okText={t('close', { keyPrefix: 'common' })}
      >
        <ApiContent id={id} idKey={idKey}></ApiContent>
      </Modal>
    </>
  );
};

export default ChatOverviewModal;

```

## Overview

**Imports** (4 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { IModalProps } from '@/interfaces/common';
import { Modal } from 'antd';
import ApiContent from './api-content';
```

**Functions/Constants** (1): ChatOverviewModal


## Detailed Component Walkthrough

### `ChatOverviewModal`
**Type**: Function/Component
**Parameters**: `{
  visible,
  hideModal,
  id,
  idKey,
}: IModalProps<any> & { id: string; name?: string; idKey: string }`


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/common-hooks, @/interfaces/common, antd
**Relative Imports** (1): ./api-content

**Related Files in `web/src/components/api-service/chat-overview-modal/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`