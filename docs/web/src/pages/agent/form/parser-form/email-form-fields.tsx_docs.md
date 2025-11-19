# Documentation: email-form-fields.tsx

**Path**: `web/src/pages/agent/form/parser-form/email-form-fields.tsx`  
**Lines**: 31  
**Size**: 909 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { MultiSelect } from '@/components/ui/multi-select';
import { buildOptions } from '@/utils/form';
import { useTranslation } from 'react-i18next';
import { ParserFields } from '../../constant/pipeline';
import { CommonProps } from './interface';
import { buildFieldNameWithPrefix } from './utils';

const options = buildOptions(ParserFields);

export function EmailFormFields({ prefix }: CommonProps) {
  const { t } = useTranslation();
  return (
    <>
      <RAGFlowFormItem
        name={buildFieldNameWithPrefix(`fields`, prefix)}
        label={t('flow.fields')}
      >
        {(field) => (
          <MultiSelect
            options={options}
            onValueChange={field.onChange}
            defaultValue={field.value}
            variant="inverted"
          ></MultiSelect>
        )}
      </RAGFlowFormItem>
    </>
  );
}

```

## Overview

**Imports** (7 total):
```typescript
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { MultiSelect } from '@/components/ui/multi-select';
import { buildOptions } from '@/utils/form';
import { useTranslation } from 'react-i18next';
import { ParserFields } from '../../constant/pipeline';
import { CommonProps } from './interface';
import { buildFieldNameWithPrefix } from './utils';
```

**Functions/Constants** (2): options, EmailFormFields


## Detailed Component Walkthrough

### `EmailFormFields`
**Type**: Function/Component
**Parameters**: `{ prefix }: CommonProps`


## Dependencies and Relationships

**External Dependencies** (4): @/components/ragflow-form, @/components/ui/multi-select, @/utils/form, react-i18next
**Relative Imports** (3): ../../constant/pipeline, ./interface, ./utils

**Related Files in `web/src/pages/agent/form/parser-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_email-form-fields.tsx`, `email-form-fields_test.tsx`