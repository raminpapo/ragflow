# File Documentation: llm-tools-select.tsx

## File Metadata
- **Path**: `web/src/components/llm-tools-select.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,150 bytes (1.12 KB)
- **Lines**: 52
- **Words**: 107
- **Characters**: 1,150
- **Last Modified**: 2025-11-19T02:13:24.439584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/llm-tools-select.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): LLMToolsSelect
**Imports** (3): @/hooks/common-hooks, @/hooks/plugin-hooks, antd

## Detailed Component Breakdown

### Component/Function: `LLMToolsSelect`


## Dependencies & Imports

- `@/hooks/common-hooks`
- `@/hooks/plugin-hooks`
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

- Potential test files: `web/src/components/llm-tools-select.tsx`, `web/src/components/llm-tools-select.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [llm-tools-select.tsx_kw.md](./llm-tools-select.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.273279*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
