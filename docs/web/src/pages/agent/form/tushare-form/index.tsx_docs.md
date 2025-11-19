# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/tushare-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,220 bytes (2.17 KB)
- **Lines**: 84
- **Words**: 216
- **Characters**: 2,220
- **Last Modified**: 2025-11-19T02:13:24.650587
- **Extension**: `.tsx`

## Original Source

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { DatePicker, DatePickerProps, Form, Input, Select } from 'antd';
import dayjs from 'dayjs';
import { useCallback, useMemo } from 'react';
import { IOperatorForm } from '../../interface';
import { TuShareSrcOptions } from '../../options';
import DynamicInputVariable from '../components/dynamic-input-variable';

const DateTimePicker = ({
  onChange,
  value,
}: {
  onChange?: (val: number | undefined) => void;
  value?: number | undefined;
}) => {
  const handleChange: DatePickerProps['onChange'] = useCallback(
    (val: any) => {
      const nextVal = val?.format('YYYY-MM-DD HH:mm:ss');
      onChange?.(nextVal ? nextVal : undefined);
    },
    [onChange],
  );
  // The value needs to be converted into a string and saved to the backend
  const nextValue = useMemo(() => {
    if (value) {
      return dayjs(value);
    }
    return undefined;
  }, [value]);

  return (
    <DatePicker
      showTime
      format="YYYY-MM-DD HH:mm:ss"
      onChange={handleChange}
      value={nextValue}
    />
  );
};

const TuShareForm = ({ onValuesChange, form, node }: IOperatorForm) => {
  const { t } = useTranslate('flow');

  const tuShareSrcOptions = useMemo(() => {
    return TuShareSrcOptions.map((x) => ({
      value: x,
      label: t(`tuShareSrcOptions.${x}`),
    }));
  }, [t]);

  return (
    <Form
      name="basic"
      autoComplete="off"
      form={form}
      onValuesChange={onValuesChange}
      layout={'vertical'}
    >
      <DynamicInputVariable node={node}></DynamicInputVariable>
      <Form.Item
        label={t('token')}
        name={'token'}
        tooltip={'Get from https://tushare.pro/'}
      >
        <Input></Input>
      </Form.Item>
      <Form.Item label={t('src')} name={'src'}>
        <Select options={tuShareSrcOptions}></Select>
      </Form.Item>
      <Form.Item label={t('startDate')} name={'start_date'}>
        <DateTimePicker />
      </Form.Item>
      <Form.Item label={t('endDate')} name={'end_date'}>
        <DateTimePicker />
      </Form.Item>
      <Form.Item label={t('keyword')} name={'keyword'}>
        <Input></Input>
      </Form.Item>
    </Form>
  );
};

export default TuShareForm;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/tushare-form/index.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): TuShareForm
**Imports** (7): @/hooks/common-hooks, antd, dayjs, react, ../../interface, ../../options, ../components/dynamic-input-variable

## Detailed Component Breakdown

### Component/Function: `DateTimePicker`

### Component/Function: `TuShareForm`


## Dependencies & Imports

- `../../interface`
- `../../options`
- `../components/dynamic-input-variable`
- `@/hooks/common-hooks`
- `antd`
- `dayjs`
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

- Potential test files: `web/src/pages/agent/form/tushare-form/index.tsx`, `web/src/pages/agent/form/tushare-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.411819*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
