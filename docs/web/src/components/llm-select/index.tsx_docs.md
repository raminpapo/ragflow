# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/components/llm-select/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,550 bytes (1.51 KB)
- **Lines**: 68
- **Words**: 133
- **Characters**: 1,550
- **Last Modified**: 2025-11-19T02:13:24.435584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/llm-select/index.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): LLMSelect
**Imports** (4): @/constants/knowledge, @/hooks/llm-hooks, antd, ../llm-setting-items

## Detailed Component Breakdown

### Component/Function: `LLMSelect`


## Dependencies & Imports

- `../llm-setting-items`
- `@/constants/knowledge`
- `@/hooks/llm-hooks`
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

- Potential test files: `web/src/components/llm-select/index.tsx`, `web/src/components/llm-select/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.246478*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
