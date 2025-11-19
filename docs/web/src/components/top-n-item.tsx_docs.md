# File Documentation: top-n-item.tsx

## File Metadata
- **Path**: `web/src/components/top-n-item.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,106 bytes (1.08 KB)
- **Lines**: 54
- **Words**: 107
- **Characters**: 1,106
- **Last Modified**: 2025-11-19T02:13:24.465585
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/top-n-item.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (3): TopNItem, topnSchema, TopNFormField
**Imports** (5): @/constants/form, @/hooks/common-hooks, antd, zod, ./slider-input-form-field

## Detailed Component Breakdown

### Component/Function: `TopNItem`

### Component/Function: `TopNFormField`


## Dependencies & Imports

- `./slider-input-form-field`
- `@/constants/form`
- `@/hooks/common-hooks`
- `antd`
- `zod`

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

- Potential test files: `web/src/components/top-n-item.tsx`, `web/src/components/top-n-item.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [top-n-item.tsx_kw.md](./top-n-item.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.531969*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
