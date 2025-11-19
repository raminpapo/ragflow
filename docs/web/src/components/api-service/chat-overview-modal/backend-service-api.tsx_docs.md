# Documentation: backend-service-api.tsx

**Path**: `web/src/components/api-service/chat-overview-modal/backend-service-api.tsx`  
**Lines**: 36  
**Size**: 829 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Button, Card, Flex, Space, Typography } from 'antd';

import { useTranslate } from '@/hooks/common-hooks';
import styles from './index.less';

const { Paragraph } = Typography;

const BackendServiceApi = ({ show }: { show(): void }) => {
  const { t } = useTranslate('chat');

  return (
    <Card
      title={
        <Space size={'large'}>
          <span>RAGFlow API</span>
          <Button onClick={show} type="primary">
            {t('apiKey')}
          </Button>
        </Space>
      }
    >
      <Flex gap={8} align="center">
        <b>{t('backendServiceApi')}</b>
        <Paragraph
          copyable={{ text: `${location.origin}` }}
          className={styles.apiLinkText}
        >
          {location.origin}
        </Paragraph>
      </Flex>
    </Card>
  );
};

export default BackendServiceApi;

```

## Overview

**Imports** (3 total):
```typescript
import { Button, Card, Flex, Space, Typography } from 'antd';
import { useTranslate } from '@/hooks/common-hooks';
import styles from './index.less';
```

**Functions/Constants** (1): BackendServiceApi


## Detailed Component Walkthrough

### `BackendServiceApi`
**Type**: Function/Component
**Parameters**: `{ show }: { show(`


## Dependencies and Relationships

**External Dependencies** (2): antd, @/hooks/common-hooks
**Relative Imports** (1): ./index.less

**Related Files in `web/src/components/api-service/chat-overview-modal/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_backend-service-api.tsx`, `backend-service-api_test.tsx`