# Documentation: max-token-number-from-field.tsx

**Path**: `web/src/components/max-token-number-from-field.tsx`  
**Lines**: 24  
**Size**: 654 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { FormLayout } from '@/constants/form';
import { useTranslate } from '@/hooks/common-hooks';
import { SliderInputFormField } from './slider-input-form-field';

interface IProps {
  initialValue?: number;
  max?: number;
}

export function MaxTokenNumberFormField({ max = 2048, initialValue }: IProps) {
  const { t } = useTranslate('knowledgeConfiguration');

  return (
    <SliderInputFormField
      name={'parser_config.chunk_token_num'}
      label={t('chunkTokenNumber')}
      tooltip={t('chunkTokenNumberTip')}
      max={max}
      defaultValue={initialValue ?? 0}
      layout={FormLayout.Horizontal}
    ></SliderInputFormField>
  );
}

```

## Overview

**Imports** (3 total):
```typescript
import { FormLayout } from '@/constants/form';
import { useTranslate } from '@/hooks/common-hooks';
import { SliderInputFormField } from './slider-input-form-field';
```

**Interfaces** (1): IProps

**Functions/Constants** (1): MaxTokenNumberFormField


## Detailed Component Walkthrough

### `MaxTokenNumberFormField`
**Type**: Function/Component
**Parameters**: `{ max = 2048, initialValue }: IProps`


## Dependencies and Relationships

**External Dependencies** (2): @/constants/form, @/hooks/common-hooks
**Relative Imports** (1): ./slider-input-form-field

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_max-token-number-from-field.tsx`, `max-token-number-from-field_test.tsx`