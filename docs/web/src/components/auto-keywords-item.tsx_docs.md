# Documentation: auto-keywords-item.tsx

**Path**: `web/src/components/auto-keywords-item.tsx`  
**Lines**: 49  
**Size**: 1400 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (2 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { Flex, Form, InputNumber, Slider } from 'antd';
```

**Functions/Constants** (2): AutoKeywordsItem, AutoQuestionsItem


## Detailed Component Walkthrough

### `AutoKeywordsItem`
**Type**: Function/Component

### `AutoQuestionsItem`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/common-hooks, antd

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_auto-keywords-item.tsx`, `auto-keywords-item_test.tsx`