# File Documentation: backend-service-api.tsx

## File Metadata
- **Path**: `web/src/components/api-service/chat-overview-modal/backend-service-api.tsx`
- **Type**: TypeScript React Component
- **Size**: 829 bytes (0.81 KB)
- **Lines**: 36
- **Words**: 75
- **Characters**: 829
- **Last Modified**: 2025-11-19T02:13:24.392584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/api-service/chat-overview-modal/backend-service-api.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): BackendServiceApi
**Imports** (3): antd, @/hooks/common-hooks, ./index.less

## Detailed Component Breakdown

### Component/Function: `BackendServiceApi`


## Dependencies & Imports

- `./index.less`
- `@/hooks/common-hooks`
- `antd`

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

- Potential test files: `web/src/components/api-service/chat-overview-modal/backend-service-api.tsx`, `web/src/components/api-service/chat-overview-modal/backend-service-api.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [backend-service-api.tsx_kw.md](./backend-service-api.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.880982*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
