# Documentation: page-rank.tsx

**Path**: `web/src/components/page-rank.tsx`  
**Lines**: 29  
**Size**: 789 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { Flex, Form, InputNumber, Slider } from 'antd';

const PageRank = () => {
  const { t } = useTranslate('knowledgeConfiguration');

  return (
    <Form.Item label={t('pageRank')} tooltip={t('pageRankTip')}>
      <Flex gap={20} align="center">
        <Flex flex={1}>
          <Form.Item
            name={['pagerank']}
            noStyle
            initialValue={0}
            rules={[{ required: true }]}
          >
            <Slider max={100} style={{ width: '100%' }} />
          </Form.Item>
        </Flex>
        <Form.Item name={['pagerank']} noStyle rules={[{ required: true }]}>
          <InputNumber max={100} min={0} />
        </Form.Item>
      </Flex>
    </Form.Item>
  );
};

export default PageRank;

```

## Overview

**Imports** (2 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { Flex, Form, InputNumber, Slider } from 'antd';
```

**Functions/Constants** (1): PageRank


## Detailed Component Walkthrough

### `PageRank`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/common-hooks, antd

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_page-rank.tsx`, `page-rank_test.tsx`