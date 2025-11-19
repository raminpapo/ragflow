# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/tushare-form/index.tsx`  
**Lines**: 84  
**Size**: 2220 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (7 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { DatePicker, DatePickerProps, Form, Input, Select } from 'antd';
import dayjs from 'dayjs';
import { useCallback, useMemo } from 'react';
import { IOperatorForm } from '../../interface';
import { TuShareSrcOptions } from '../../options';
import DynamicInputVariable from '../components/dynamic-input-variable';
```

**Functions/Constants** (6): DateTimePicker, handleChange, nextVal, nextValue, TuShareForm, tuShareSrcOptions


## Detailed Component Walkthrough

### `DateTimePicker`
**Type**: Function/Component
**Parameters**: `{
  onChange,
  value,
}: {
  onChange?: (val: number | undefined`

### `TuShareForm`
**Type**: Function/Component
**Parameters**: `{ onValuesChange, form, node }: IOperatorForm`


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/common-hooks, antd, dayjs, react
**Relative Imports** (3): ../../interface, ../../options, ../components/dynamic-input-variable

**Related Files in `web/src/pages/agent/form/tushare-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`