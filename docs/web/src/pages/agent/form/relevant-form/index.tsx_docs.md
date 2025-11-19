# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/relevant-form/index.tsx`  
**Lines**: 50  
**Size**: 1429 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import LLMSelect from '@/components/llm-select';
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Select } from 'antd';
import { Operator } from '../../constant';
import { useBuildFormSelectOptions } from '../../form-hooks';
import { IOperatorForm } from '../../interface';
import { useWatchConnectionChanges } from './hooks';

const RelevantForm = ({ onValuesChange, form, node }: IOperatorForm) => {
  const { t } = useTranslate('flow');
  const buildRelevantOptions = useBuildFormSelectOptions(
    Operator.Relevant,
    node?.id,
  );
  useWatchConnectionChanges({ nodeId: node?.id, form });

  return (
    <Form
      name="basic"
      labelCol={{ span: 4 }}
      wrapperCol={{ span: 20 }}
      onValuesChange={onValuesChange}
      autoComplete="off"
      form={form}
    >
      <Form.Item
        name={'llm_id'}
        label={t('model', { keyPrefix: 'chat' })}
        tooltip={t('modelTip', { keyPrefix: 'chat' })}
      >
        <LLMSelect></LLMSelect>
      </Form.Item>
      <Form.Item label={t('yes')} name={'yes'}>
        <Select
          allowClear
          options={buildRelevantOptions([form?.getFieldValue('no')])}
        />
      </Form.Item>
      <Form.Item label={t('no')} name={'no'}>
        <Select
          allowClear
          options={buildRelevantOptions([form?.getFieldValue('yes')])}
        />
      </Form.Item>
    </Form>
  );
};

export default RelevantForm;

```

## Overview

**Imports** (7 total):
```typescript
import LLMSelect from '@/components/llm-select';
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Select } from 'antd';
import { Operator } from '../../constant';
import { useBuildFormSelectOptions } from '../../form-hooks';
import { IOperatorForm } from '../../interface';
import { useWatchConnectionChanges } from './hooks';
```

**Functions/Constants** (2): RelevantForm, buildRelevantOptions


## Detailed Component Walkthrough

### `RelevantForm`
**Type**: Function/Component
**Parameters**: `{ onValuesChange, form, node }: IOperatorForm`


## Dependencies and Relationships

**External Dependencies** (3): @/components/llm-select, @/hooks/common-hooks, antd
**Relative Imports** (4): ../../constant, ../../form-hooks, ../../interface, ./hooks

**Related Files in `web/src/pages/agent/form/relevant-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`