# Documentation: llm-form-field.tsx

**Path**: `web/src/components/llm-setting-items/llm-form-field.tsx`  
**Lines**: 26  
**Size**: 775 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { LlmModelType } from '@/constants/knowledge';
import { useComposeLlmOptionsByModelTypes } from '@/hooks/llm-hooks';
import { useTranslation } from 'react-i18next';
import { SelectWithSearch } from '../originui/select-with-search';
import { RAGFlowFormItem } from '../ragflow-form';

export type LLMFormFieldProps = {
  options?: any[];
  name?: string;
};

export function LLMFormField({ options, name }: LLMFormFieldProps) {
  const { t } = useTranslation();

  const modelOptions = useComposeLlmOptionsByModelTypes([
    LlmModelType.Chat,
    LlmModelType.Image2text,
  ]);

  return (
    <RAGFlowFormItem name={name || 'llm_id'} label={t('chat.model')}>
      <SelectWithSearch options={options || modelOptions}></SelectWithSearch>
    </RAGFlowFormItem>
  );
}

```

## Overview

**Imports** (5 total):
```typescript
import { LlmModelType } from '@/constants/knowledge';
import { useComposeLlmOptionsByModelTypes } from '@/hooks/llm-hooks';
import { useTranslation } from 'react-i18next';
import { SelectWithSearch } from '../originui/select-with-search';
import { RAGFlowFormItem } from '../ragflow-form';
```

**Type Definitions** (1): LLMFormFieldProps

**Functions/Constants** (2): LLMFormField, modelOptions


## Detailed Component Walkthrough

### `LLMFormField`
**Type**: Function/Component
**Parameters**: `{ options, name }: LLMFormFieldProps`


## Dependencies and Relationships

**External Dependencies** (3): @/constants/knowledge, @/hooks/llm-hooks, react-i18next
**Relative Imports** (2): ../originui/select-with-search, ../ragflow-form

**Related Files in `web/src/components/llm-setting-items/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_llm-form-field.tsx`, `llm-form-field_test.tsx`