# File Documentation: image-form-fields.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/parser-form/image-form-fields.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,960 bytes (1.91 KB)
- **Lines**: 61
- **Words**: 151
- **Characters**: 1,960
- **Last Modified**: 2025-11-19T02:13:24.625586
- **Extension**: `.tsx`

## Original Source

```tsx
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { Textarea } from '@/components/ui/textarea';
import { buildOptions } from '@/utils/form';
import { isEmpty } from 'lodash';
import { useEffect, useMemo } from 'react';
import { useFormContext, useWatch } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { ImageParseMethod } from '../../constant/pipeline';
import { LanguageFormField, ParserMethodFormField } from './common-form-fields';
import { CommonProps } from './interface';
import { useSetInitialLanguage } from './use-set-initial-language';
import { buildFieldNameWithPrefix } from './utils';

export function ImageFormFields({ prefix }: CommonProps) {
  const { t } = useTranslation();
  const form = useFormContext();
  const options = buildOptions(
    ImageParseMethod,
    t,
    'flow.imageParseMethodOptions',
  );
  const parseMethodName = buildFieldNameWithPrefix('parse_method', prefix);

  const parseMethod = useWatch({
    name: parseMethodName,
  });

  const languageShown = useMemo(() => {
    return !isEmpty(parseMethod) && parseMethod !== ImageParseMethod.OCR;
  }, [parseMethod]);

  useEffect(() => {
    if (isEmpty(form.getValues(parseMethodName))) {
      form.setValue(parseMethodName, ImageParseMethod.OCR, {
        shouldValidate: true,
        shouldDirty: true,
      });
    }
  }, [form, parseMethodName]);

  useSetInitialLanguage({ prefix, languageShown });

  return (
    <>
      <ParserMethodFormField
        prefix={prefix}
        optionsWithoutLLM={options}
      ></ParserMethodFormField>
      {languageShown && <LanguageFormField prefix={prefix}></LanguageFormField>}
      {languageShown && (
        <RAGFlowFormItem
          name={buildFieldNameWithPrefix('system_prompt', prefix)}
          label={t('flow.systemPrompt')}
        >
          <Textarea placeholder={t('flow.systemPromptPlaceholder')} />
        </RAGFlowFormItem>
      )}
    </>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/parser-form/image-form-fields.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ImageFormFields
**Imports** (12): @/components/ragflow-form, @/components/ui/textarea, @/utils/form, lodash, react, react-hook-form, react-i18next, ../../constant/pipeline, ./common-form-fields, ./interface, ./use-set-initial-language, ./utils

## Detailed Component Breakdown

### Component/Function: `ImageFormFields`


## Dependencies & Imports

- `../../constant/pipeline`
- `./common-form-fields`
- `./interface`
- `./use-set-initial-language`
- `./utils`
- `@/components/ragflow-form`
- `@/components/ui/textarea`
- `@/utils/form`
- `lodash`
- `react-hook-form`
- `react-i18next`
- `react`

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

- Potential test files: `web/src/pages/agent/form/parser-form/image-form-fields.tsx`, `web/src/pages/agent/form/parser-form/image-form-fields.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [image-form-fields.tsx_kw.md](./image-form-fields.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.218518*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
