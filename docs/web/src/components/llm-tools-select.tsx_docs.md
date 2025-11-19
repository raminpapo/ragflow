# Documentation: llm-tools-select.tsx

**Path**: `web/src/components/llm-tools-select.tsx`  
**Lines**: 52  
**Size**: 1150 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { useLlmToolsList } from '@/hooks/plugin-hooks';
import { Select, Space } from 'antd';

interface IProps {
  value?: string;
  onChange?: (value: string) => void;
  disabled?: boolean;
}

const LLMToolsSelect = ({ value, onChange, disabled }: IProps) => {
  const { t } = useTranslate("llmTools");
  const tools = useLlmToolsList();

  function wrapTranslation(text: string): string {
    if (!text) {
      return text;
    }

    if (text.startsWith("$t:")) {
      return t(text.substring(3));
    }

    return text;
  }

  const toolOptions = tools.map(t => ({
    label: wrapTranslation(t.displayName),
    description: wrapTranslation(t.displayDescription),
    value: t.name,
    title: wrapTranslation(t.displayDescription),
  }));

  return (
    <Select
      mode="multiple"
      options={toolOptions}
      optionRender={option => (
        <Space size="large">
          {option.label}
          {option.data.description}
        </Space>
      )}
      onChange={onChange}
      value={value}
      disabled={disabled}
    ></Select>
  );
};

export default LLMToolsSelect;

```

## Overview

**Imports** (3 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { useLlmToolsList } from '@/hooks/plugin-hooks';
import { Select, Space } from 'antd';
```

**Interfaces** (1): IProps

**Functions/Constants** (4): LLMToolsSelect, tools, wrapTranslation, toolOptions


## Detailed Component Walkthrough

### `LLMToolsSelect`
**Type**: Function/Component
**Parameters**: `{ value, onChange, disabled }: IProps`

### `wrapTranslation`
**Type**: Function/Component
**Parameters**: `text: string`


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/common-hooks, @/hooks/plugin-hooks, antd

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_llm-tools-select.tsx`, `llm-tools-select_test.tsx`