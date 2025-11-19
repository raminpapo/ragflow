# File Documentation: auto-keywords-form-field.tsx

## File Metadata
- **Path**: `web/src/components/auto-keywords-form-field.tsx`
- **Type**: TypeScript React Component
- **Size**: 860 bytes (0.84 KB)
- **Lines**: 34
- **Words**: 70
- **Characters**: 860
- **Last Modified**: 2025-11-19T02:13:24.395584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/auto-keywords-form-field.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): AutoKeywordsFormField, AutoQuestionsFormField
**Imports** (3): @/constants/form, @/hooks/common-hooks, ./slider-input-form-field

## Detailed Component Breakdown

### Component/Function: `AutoKeywordsFormField`

### Component/Function: `AutoQuestionsFormField`


## Dependencies & Imports

- `./slider-input-form-field`
- `@/constants/form`
- `@/hooks/common-hooks`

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

- Potential test files: `web/src/components/auto-keywords-form-field.tsx`, `web/src/components/auto-keywords-form-field.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [auto-keywords-form-field.tsx_kw.md](./auto-keywords-form-field.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.906532*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
