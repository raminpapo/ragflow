# File Documentation: page-rank.tsx

## File Metadata
- **Path**: `web/src/components/page-rank.tsx`
- **Type**: TypeScript React Component
- **Size**: 789 bytes (0.77 KB)
- **Lines**: 29
- **Words**: 76
- **Characters**: 789
- **Last Modified**: 2025-11-19T02:13:24.453584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/page-rank.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): PageRank
**Imports** (2): @/hooks/common-hooks, antd

## Detailed Component Breakdown

### Component/Function: `PageRank`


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

- Potential test files: `web/src/components/page-rank.tsx`, `web/src/components/page-rank.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [page-rank.tsx_kw.md](./page-rank.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.407573*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
