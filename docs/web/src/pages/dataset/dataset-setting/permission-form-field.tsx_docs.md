# Documentation: permission-form-field.tsx

**Path**: `web/src/pages/dataset/dataset-setting/permission-form-field.tsx`  
**Lines**: 30  
**Size**: 864 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { SelectWithSearch } from '@/components/originui/select-with-search';
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { PermissionRole } from '@/constants/permission';
import { useMemo } from 'react';
import { useTranslation } from 'react-i18next';

export function PermissionFormField() {
  const { t } = useTranslation();
  const teamOptions = useMemo(() => {
    return Object.values(PermissionRole).map((x) => ({
      label: t('knowledgeConfiguration.' + x),
      value: x,
    }));
  }, [t]);

  return (
    <RAGFlowFormItem
      name="permission"
      label={t('knowledgeConfiguration.permissions')}
      tooltip={t('knowledgeConfiguration.permissionsTip')}
      horizontal
    >
      <SelectWithSearch
        options={teamOptions}
        triggerClassName="w-3/4"
      ></SelectWithSearch>
    </RAGFlowFormItem>
  );
}

```

## Overview

**Imports** (5 total):
```typescript
import { SelectWithSearch } from '@/components/originui/select-with-search';
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { PermissionRole } from '@/constants/permission';
import { useMemo } from 'react';
import { useTranslation } from 'react-i18next';
```

**Functions/Constants** (2): PermissionFormField, teamOptions


## Detailed Component Walkthrough

### `PermissionFormField`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (5): @/components/originui/select-with-search, @/components/ragflow-form, @/constants/permission, react, react-i18next

**Related Files in `web/src/pages/dataset/dataset-setting/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_permission-form-field.tsx`, `permission-form-field_test.tsx`