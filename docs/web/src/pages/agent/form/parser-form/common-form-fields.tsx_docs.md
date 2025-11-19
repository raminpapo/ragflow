# File Documentation: common-form-fields.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/parser-form/common-form-fields.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,816 bytes (2.75 KB)
- **Lines**: 107
- **Words**: 215
- **Characters**: 2,816
- **Last Modified**: 2025-11-19T02:13:24.624586
- **Extension**: `.tsx`

## Original Source

```tsx
import { crossLanguageOptions } from '@/components/cross-language-form-field';
import { LayoutRecognizeFormField } from '@/components/layout-recognize-form-field';
import {
  LLMFormField,
  LLMFormFieldProps,
} from '@/components/llm-setting-items/llm-form-field';
import {
  SelectWithSearch,
  SelectWithSearchFlagOptionType,
} from '@/components/originui/select-with-search';
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { upperCase, upperFirst } from 'lodash';
import { useTranslation } from 'react-i18next';
import {
  FileType,
  OutputFormatMap,
  SpreadsheetOutputFormat,
} from '../../constant/pipeline';
import { CommonProps } from './interface';
import { buildFieldNameWithPrefix } from './utils';

const UppercaseFields = [
  SpreadsheetOutputFormat.Html,
  SpreadsheetOutputFormat.Json,
];

function buildOutputOptionsFormatMap() {
  return Object.entries(OutputFormatMap).reduce<
    Record<string, SelectWithSearchFlagOptionType[]>
  >((pre, [key, value]) => {
    pre[key] = Object.values(value).map((v) => ({
      label: UppercaseFields.some((x) => x === v)
        ? upperCase(v)
        : upperFirst(v),
      value: v,
    }));
    return pre;
  }, {});
}

export type OutputFormatFormFieldProps = CommonProps & {
  fileType: FileType;
};

export function OutputFormatFormField({
  prefix,
  fileType,
}: OutputFormatFormFieldProps) {
  const { t } = useTranslation();
  return (
    <RAGFlowFormItem
      name={buildFieldNameWithPrefix(`output_format`, prefix)}
      label={t('flow.outputFormat')}
    >
      <SelectWithSearch
        options={buildOutputOptionsFormatMap()[fileType]}
      ></SelectWithSearch>
    </RAGFlowFormItem>
  );
}

export function ParserMethodFormField({
  prefix,
  optionsWithoutLLM,
}: CommonProps & { optionsWithoutLLM?: { value: string; label: string }[] }) {
  const { t } = useTranslation();
  return (
    <LayoutRecognizeFormField
      name={buildFieldNameWithPrefix(`parse_method`, prefix)}
      horizontal={false}
      optionsWithoutLLM={optionsWithoutLLM}
      label={t('flow.parserMethod')}
    ></LayoutRecognizeFormField>
  );
}

export function LargeModelFormField({
  prefix,
  options,
}: CommonProps & Pick<LLMFormFieldProps, 'options'>) {
  return (
    <LLMFormField
      name={buildFieldNameWithPrefix('llm_id', prefix)}
      options={options}
    ></LLMFormField>
  );
}

export function LanguageFormField({ prefix }: CommonProps) {
  const { t } = useTranslation();

  return (
    <RAGFlowFormItem
      name={buildFieldNameWithPrefix(`lang`, prefix)}
      label={t('flow.lang')}
    >
      {(field) => (
        <SelectWithSearch
          options={crossLanguageOptions}
          value={field.value}
          onChange={field.onChange}
        ></SelectWithSearch>
      )}
    </RAGFlowFormItem>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/parser-form/common-form-fields.tsx`.

Contains 0 class(es) and approximately 5 function(s).

## Structure Analysis

**Exports** (5): type, OutputFormatFormField, ParserMethodFormField, LargeModelFormField, LanguageFormField
**Imports** (7): @/components/cross-language-form-field, @/components/layout-recognize-form-field, @/components/ragflow-form, lodash, react-i18next, ./interface, ./utils

## Detailed Component Breakdown

### Component/Function: `UppercaseFields`

### Component/Function: `OutputFormatFormField`

### Component/Function: `ParserMethodFormField`

### Component/Function: `LargeModelFormField`

### Component/Function: `LanguageFormField`


## Dependencies & Imports

- `./interface`
- `./utils`
- `@/components/cross-language-form-field`
- `@/components/layout-recognize-form-field`
- `@/components/ragflow-form`
- `lodash`
- `react-i18next`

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

- Potential test files: `web/src/pages/agent/form/parser-form/common-form-fields.tsx`, `web/src/pages/agent/form/parser-form/common-form-fields.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [common-form-fields.tsx_kw.md](./common-form-fields.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.212207*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
