# Documentation: top-n-item.tsx

**Path**: `web/src/components/top-n-item.tsx`  
**Lines**: 54  
**Size**: 1106 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { FormLayout } from '@/constants/form';
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Slider } from 'antd';
import { z } from 'zod';
import { SliderInputFormField } from './slider-input-form-field';

type FieldType = {
  top_n?: number;
};

interface IProps {
  initialValue?: number;
  max?: number;
}

const TopNItem = ({ initialValue = 8, max = 30 }: IProps) => {
  const { t } = useTranslate('chat');

  return (
    <Form.Item<FieldType>
      label={t('topN')}
      name={'top_n'}
      initialValue={initialValue}
      tooltip={t('topNTip')}
    >
      <Slider max={max} />
    </Form.Item>
  );
};

export default TopNItem;

interface SimilaritySliderFormFieldProps {
  max?: number;
}

export const topnSchema = {
  top_n: z.number().optional(),
};

export function TopNFormField({ max = 30 }: SimilaritySliderFormFieldProps) {
  const { t } = useTranslate('chat');

  return (
    <SliderInputFormField
      name={'top_n'}
      label={t('topN')}
      max={max}
      tooltip={t('topNTip')}
      layout={FormLayout.Vertical}
    ></SliderInputFormField>
  );
}

```

## Overview

**Imports** (5 total):
```typescript
import { FormLayout } from '@/constants/form';
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Slider } from 'antd';
import { z } from 'zod';
import { SliderInputFormField } from './slider-input-form-field';
```

**Interfaces** (2): IProps, SimilaritySliderFormFieldProps

**Type Definitions** (1): FieldType

**Functions/Constants** (3): TopNItem, topnSchema, TopNFormField


## Detailed Component Walkthrough

### `TopNItem`
**Type**: Function/Component
**Parameters**: `{ initialValue = 8, max = 30 }: IProps`

### `TopNFormField`
**Type**: Function/Component
**Parameters**: `{ max = 30 }: SimilaritySliderFormFieldProps`


## Dependencies and Relationships

**External Dependencies** (4): @/constants/form, @/hooks/common-hooks, antd, zod
**Relative Imports** (1): ./slider-input-form-field

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_top-n-item.tsx`, `top-n-item_test.tsx`