# Documentation: page-rank-form-field.tsx

**Path**: `web/src/components/page-rank-form-field.tsx`  
**Lines**: 22  
**Size**: 545 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { FormLayout } from '@/constants/form';
import { useTranslate } from '@/hooks/common-hooks';
import { SliderInputFormField } from './slider-input-form-field';

export function PageRankFormField() {
  const { t } = useTranslate('knowledgeConfiguration');

  return (
    <SliderInputFormField
      name={'pagerank'}
      label={t('pageRank')}
      tooltip={t('pageRankTip')}
      defaultValue={0}
      max={100}
      min={0}
      layout={FormLayout.Horizontal}
    ></SliderInputFormField>
  );
}

export default PageRankFormField;

```

## Overview

**Imports** (3 total):
```typescript
import { FormLayout } from '@/constants/form';
import { useTranslate } from '@/hooks/common-hooks';
import { SliderInputFormField } from './slider-input-form-field';
```

**Functions/Constants** (1): PageRankFormField


## Detailed Component Walkthrough

### `PageRankFormField`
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

**Test files**: Look for `test_page-rank-form-field.tsx`, `page-rank-form-field_test.tsx`