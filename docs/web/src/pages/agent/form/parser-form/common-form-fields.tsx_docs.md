# Documentation: common-form-fields.tsx

**Path**: `web/src/pages/agent/form/parser-form/common-form-fields.tsx`  
**Lines**: 107  
**Size**: 2816 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (10 total):
```typescript
import { crossLanguageOptions } from '@/components/cross-language-form-field';
import { LayoutRecognizeFormField } from '@/components/layout-recognize-form-field';
import {
import {
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { upperCase, upperFirst } from 'lodash';
import { useTranslation } from 'react-i18next';
import {
import { CommonProps } from './interface';
import { buildFieldNameWithPrefix } from './utils';
```

**Type Definitions** (1): OutputFormatFormFieldProps

**Functions/Constants** (6): UppercaseFields, buildOutputOptionsFormatMap, OutputFormatFormField, ParserMethodFormField, LargeModelFormField, LanguageFormField


## Detailed Component Walkthrough

### `buildOutputOptionsFormatMap`
**Type**: Function/Component

### `OutputFormatFormField`
**Type**: Function/Component
**Parameters**: `{
  prefix,
  fileType,
}: OutputFormatFormFieldProps`

### `ParserMethodFormField`
**Type**: Function/Component
**Parameters**: `{
  prefix,
  optionsWithoutLLM,
}: CommonProps & { optionsWithoutLLM?: { value: string; label: string }[] }`

### `LargeModelFormField`
**Type**: Function/Component
**Parameters**: `{
  prefix,
  options,
}: CommonProps & Pick<LLMFormFieldProps, 'options'>`

### `LanguageFormField`
**Type**: Function/Component
**Parameters**: `{ prefix }: CommonProps`


## Dependencies and Relationships

**External Dependencies** (5): @/components/cross-language-form-field, @/components/layout-recognize-form-field, @/components/ragflow-form, lodash, react-i18next
**Relative Imports** (2): ./interface, ./utils

**Related Files in `web/src/pages/agent/form/parser-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_common-form-fields.tsx`, `common-form-fields_test.tsx`