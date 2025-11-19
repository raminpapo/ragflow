# Documentation: auto-keywords-form-field.tsx

**Path**: `web/src/components/auto-keywords-form-field.tsx`  
**Lines**: 34  
**Size**: 860 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { FormLayout } from '@/constants/form';
import { useTranslate } from '@/hooks/common-hooks';
import { SliderInputFormField } from './slider-input-form-field';

export function AutoKeywordsFormField() {
  const { t } = useTranslate('knowledgeDetails');

  return (
    <SliderInputFormField
      name={'parser_config.auto_keywords'}
      label={t('autoKeywords')}
      max={30}
      min={0}
      tooltip={t('autoKeywordsTip')}
      layout={FormLayout.Horizontal}
    ></SliderInputFormField>
  );
}

export function AutoQuestionsFormField() {
  const { t } = useTranslate('knowledgeDetails');

  return (
    <SliderInputFormField
      name={'parser_config.auto_questions'}
      label={t('autoQuestions')}
      max={10}
      min={0}
      tooltip={t('autoQuestionsTip')}
      layout={FormLayout.Horizontal}
    ></SliderInputFormField>
  );
}

```

## Overview

**Imports** (3 total):
```typescript
import { FormLayout } from '@/constants/form';
import { useTranslate } from '@/hooks/common-hooks';
import { SliderInputFormField } from './slider-input-form-field';
```

**Functions/Constants** (2): AutoKeywordsFormField, AutoQuestionsFormField


## Detailed Component Walkthrough

### `AutoKeywordsFormField`
**Type**: Function/Component

### `AutoQuestionsFormField`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/constants/form, @/hooks/common-hooks
**Relative Imports** (1): ./slider-input-form-field

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_auto-keywords-form-field.tsx`, `auto-keywords-form-field_test.tsx`