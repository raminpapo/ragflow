# File Documentation: max-token-number.tsx

## File Metadata
- **Path**: `web/src/components/max-token-number.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,098 bytes (1.07 KB)
- **Lines**: 38
- **Words**: 95
- **Characters**: 1,098
- **Last Modified**: 2025-11-19T02:13:24.439584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/max-token-number.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): MaxTokenNumber
**Imports** (2): @/hooks/common-hooks, antd

## Detailed Component Breakdown

### Component/Function: `MaxTokenNumber`


## Dependencies & Imports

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

- Potential test files: `web/src/components/max-token-number.tsx`, `web/src/components/max-token-number.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [max-token-number.tsx_kw.md](./max-token-number.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.278837*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
