# Documentation: delimiter.tsx

**Path**: `web/src/components/delimiter.tsx`  
**Lines**: 43  
**Size**: 1028 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Form, Input } from 'antd';
import { useTranslation } from 'react-i18next';

interface IProps {
  value?: string | undefined;
  onChange?: (val: string | undefined) => void;
  maxLength?: number;
}

export const DelimiterInput = ({ value, onChange, maxLength }: IProps) => {
  const nextValue = value?.replaceAll('\n', '\\n');
  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const val = e.target.value;
    const nextValue = val.replaceAll('\\n', '\n');
    onChange?.(nextValue);
  };
  return (
    <Input
      value={nextValue}
      onChange={handleInputChange}
      maxLength={maxLength}
    ></Input>
  );
};

const Delimiter = () => {
  const { t } = useTranslation();

  return (
    <Form.Item
      name={['parser_config', 'delimiter']}
      label={t('knowledgeDetails.delimiter')}
      initialValue={`\n`}
      rules={[{ required: true }]}
      tooltip={t('knowledgeDetails.delimiterTip')}
    >
      <DelimiterInput />
    </Form.Item>
  );
};

export default Delimiter;

```

## Overview

**Imports** (2 total):
```typescript
import { Form, Input } from 'antd';
import { useTranslation } from 'react-i18next';
```

**Interfaces** (1): IProps

**Functions/Constants** (6): DelimiterInput, nextValue, handleInputChange, val, nextValue, Delimiter


## Detailed Component Walkthrough

### `DelimiterInput`
**Type**: Function/Component
**Parameters**: `{ value, onChange, maxLength }: IProps`

### `handleInputChange`
**Type**: Function/Component
**Parameters**: `e: React.ChangeEvent<HTMLInputElement>`

### `Delimiter`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): antd, react-i18next

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_delimiter.tsx`, `delimiter_test.tsx`