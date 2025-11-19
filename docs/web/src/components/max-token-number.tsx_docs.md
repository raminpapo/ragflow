# Documentation: max-token-number.tsx

**Path**: `web/src/components/max-token-number.tsx`  
**Lines**: 38  
**Size**: 1098 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { Flex, Form, InputNumber, Slider } from 'antd';

interface IProps {
  initialValue?: number;
  max?: number;
}

const MaxTokenNumber = ({ initialValue = 512, max = 2048 }: IProps) => {
  const { t } = useTranslate('knowledgeConfiguration');

  return (
    <Form.Item label={t('chunkTokenNumber')} tooltip={t('chunkTokenNumberTip')}>
      <Flex gap={20} align="center">
        <Flex flex={1}>
          <Form.Item
            name={['parser_config', 'chunk_token_num']}
            noStyle
            initialValue={initialValue}
            rules={[{ required: true, message: t('chunkTokenNumberMessage') }]}
          >
            <Slider max={max} style={{ width: '100%' }} />
          </Form.Item>
        </Flex>
        <Form.Item
          name={['parser_config', 'chunk_token_num']}
          noStyle
          rules={[{ required: true, message: t('chunkTokenNumberMessage') }]}
        >
          <InputNumber max={max} min={0} />
        </Form.Item>
      </Flex>
    </Form.Item>
  );
};

export default MaxTokenNumber;

```

## Overview

**Imports** (2 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { Flex, Form, InputNumber, Slider } from 'antd';
```

**Interfaces** (1): IProps

**Functions/Constants** (1): MaxTokenNumber


## Detailed Component Walkthrough

### `MaxTokenNumber`
**Type**: Function/Component
**Parameters**: `{ initialValue = 512, max = 2048 }: IProps`


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/common-hooks, antd

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_max-token-number.tsx`, `max-token-number_test.tsx`