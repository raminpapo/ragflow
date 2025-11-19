# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/relevant-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,429 bytes (1.40 KB)
- **Lines**: 50
- **Words**: 126
- **Characters**: 1,429
- **Last Modified**: 2025-11-19T02:13:24.629586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/relevant-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): RelevantForm
**Imports** (7): @/components/llm-select, @/hooks/common-hooks, antd, ../../constant, ../../form-hooks, ../../interface, ./hooks

## Detailed Component Breakdown

### Component/Function: `RelevantForm`


## Dependencies & Imports

- `../../constant`
- `../../form-hooks`
- `../../interface`
- `./hooks`
- `@/components/llm-select`
- `@/hooks/common-hooks`
- `antd`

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

- Potential test files: `web/src/pages/agent/form/relevant-form/index.tsx`, `web/src/pages/agent/form/relevant-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.253272*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
