# File Documentation: permission-form-field.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/dataset-setting/permission-form-field.tsx`
- **Type**: TypeScript React Component
- **Size**: 864 bytes (0.84 KB)
- **Lines**: 30
- **Words**: 72
- **Characters**: 864
- **Last Modified**: 2025-11-19T02:13:24.737587
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/dataset-setting/permission-form-field.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): PermissionFormField
**Imports** (5): @/components/originui/select-with-search, @/components/ragflow-form, @/constants/permission, react, react-i18next

## Detailed Component Breakdown

### Component/Function: `PermissionFormField`


## Dependencies & Imports

- `@/components/originui/select-with-search`
- `@/components/ragflow-form`
- `@/constants/permission`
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

- Potential test files: `web/src/pages/dataset/dataset-setting/permission-form-field.tsx`, `web/src/pages/dataset/dataset-setting/permission-form-field.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [permission-form-field.tsx_kw.md](./permission-form-field.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.356811*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
