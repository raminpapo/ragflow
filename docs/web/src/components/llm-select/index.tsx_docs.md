# Documentation: index.tsx

**Path**: `web/src/components/llm-select/index.tsx`  
**Lines**: 68  
**Size**: 1550 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { LlmModelType } from '@/constants/knowledge';
import { useComposeLlmOptionsByModelTypes } from '@/hooks/llm-hooks';
import { Popover as AntPopover, Select as AntSelect } from 'antd';
import LlmSettingItems from '../llm-setting-items';

interface IProps {
  id?: string;
  value?: string;
  onInitialValue?: (value: string, option: any) => void;
  onChange?: (value: string, option: any) => void;
  disabled?: boolean;
}

const LLMSelect = ({
  id,
  value,
  onInitialValue,
  onChange,
  disabled,
}: IProps) => {
  const modelOptions = useComposeLlmOptionsByModelTypes([
    LlmModelType.Chat,
    LlmModelType.Image2text,
  ]);

  if (onInitialValue && value) {
    for (const modelOption of modelOptions) {
      for (const option of modelOption.options) {
        if (option.value === value) {
          onInitialValue(value, option);
          break;
        }
      }
    }
  }

  const content = (
    <div style={{ width: 400 }}>
      <LlmSettingItems
        onChange={onChange}
        formItemLayout={{ labelCol: { span: 10 }, wrapperCol: { span: 14 } }}
      ></LlmSettingItems>
    </div>
  );

  return (
    <AntPopover
      content={content}
      trigger="click"
      placement="left"
      arrow={false}
      destroyTooltipOnHide
    >
      <AntSelect
        options={modelOptions}
        style={{ width: '100%' }}
        dropdownStyle={{ display: 'none' }}
        id={id}
        value={value}
        onChange={onChange}
        disabled={disabled}
      />
    </AntPopover>
  );
};

export default LLMSelect;

```

## Overview

**Imports** (4 total):
```typescript
import { LlmModelType } from '@/constants/knowledge';
import { useComposeLlmOptionsByModelTypes } from '@/hooks/llm-hooks';
import { Popover as AntPopover, Select as AntSelect } from 'antd';
import LlmSettingItems from '../llm-setting-items';
```

**Interfaces** (1): IProps

**Functions/Constants** (5): LLMSelect, modelOptions, modelOption, option, content


## Detailed Component Walkthrough

### `LLMSelect`
**Type**: Function/Component
**Parameters**: `{
  id,
  value,
  onInitialValue,
  onChange,
  disabled,
}: IProps`

### `content`
**Type**: Function/Component
**Parameters**: `
    <div style={{ width: 400 }}>
      <LlmSettingItems
        onChange={onChange}
        formItemLayout={{ labelCol: { span: 10 }, wrapperCol: { span: 14 } }}
      ></LlmSettingItems>
    </div>
  `


## Dependencies and Relationships

**External Dependencies** (3): @/constants/knowledge, @/hooks/llm-hooks, antd
**Relative Imports** (1): ../llm-setting-items

**Related Files in `web/src/components/llm-select/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`