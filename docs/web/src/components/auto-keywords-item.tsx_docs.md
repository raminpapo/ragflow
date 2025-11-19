# File Documentation: auto-keywords-item.tsx

## File Metadata
- **Path**: `web/src/components/auto-keywords-item.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,400 bytes (1.37 KB)
- **Lines**: 49
- **Words**: 127
- **Characters**: 1,400
- **Last Modified**: 2025-11-19T02:13:24.395584
- **Extension**: `.tsx`

## Original Source

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { Flex, Form, InputNumber, Slider } from 'antd';

export const AutoKeywordsItem = () => {
  const { t } = useTranslate('knowledgeDetails');

  return (
    <Form.Item label={t('autoKeywords')} tooltip={t('autoKeywordsTip')}>
      <Flex gap={20} align="center">
        <Flex flex={1}>
          <Form.Item
            name={['parser_config', 'auto_keywords']}
            noStyle
            initialValue={0}
          >
            <Slider max={30} style={{ width: '100%' }} />
          </Form.Item>
        </Flex>
        <Form.Item name={['parser_config', 'auto_keywords']} noStyle>
          <InputNumber max={30} min={0} />
        </Form.Item>
      </Flex>
    </Form.Item>
  );
};

export const AutoQuestionsItem = () => {
  const { t } = useTranslate('knowledgeDetails');

  return (
    <Form.Item label={t('autoQuestions')} tooltip={t('autoQuestionsTip')}>
      <Flex gap={20} align="center">
        <Flex flex={1}>
          <Form.Item
            name={['parser_config', 'auto_questions']}
            noStyle
            initialValue={0}
          >
            <Slider max={10} style={{ width: '100%' }} />
          </Form.Item>
        </Flex>
        <Form.Item name={['parser_config', 'auto_questions']} noStyle>
          <InputNumber max={10} min={0} />
        </Form.Item>
      </Flex>
    </Form.Item>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/auto-keywords-item.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): AutoKeywordsItem, AutoQuestionsItem
**Imports** (2): @/hooks/common-hooks, antd

## Detailed Component Breakdown

### Component/Function: `AutoKeywordsItem`

### Component/Function: `AutoQuestionsItem`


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

- Potential test files: `web/src/components/auto-keywords-item.tsx`, `web/src/components/auto-keywords-item.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [auto-keywords-item.tsx_kw.md](./auto-keywords-item.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.909505*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
