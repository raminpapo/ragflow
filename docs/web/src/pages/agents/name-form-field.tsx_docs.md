# Documentation: name-form-field.tsx

**Path**: `web/src/pages/agents/name-form-field.tsx`  
**Lines**: 24  
**Size**: 616 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { Input } from '@/components/ui/input';
import i18n from '@/locales/config';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';

export const NameFormSchema = {
  name: z
    .string()
    .min(1, {
      message: i18n.t('common.namePlaceholder'),
    })
    .trim(),
};

export function NameFormField() {
  const { t } = useTranslation();
  return (
    <RAGFlowFormItem name="name" required label={t('common.name')}>
      <Input placeholder={t('common.namePlaceholder')} autoComplete="off" />
    </RAGFlowFormItem>
  );
}

```

## Overview

**Imports** (5 total):
```typescript
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { Input } from '@/components/ui/input';
import i18n from '@/locales/config';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';
```

**Functions/Constants** (2): NameFormSchema, NameFormField


## Detailed Component Walkthrough

### `NameFormField`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (5): @/components/ragflow-form, @/components/ui/input, @/locales/config, react-i18next, zod

**Related Files in `web/src/pages/agents/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_name-form-field.tsx`, `name-form-field_test.tsx`