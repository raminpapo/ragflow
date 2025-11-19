# Documentation: cross-language-item.tsx

**Path**: `web/src/components/cross-language-item.tsx`  
**Lines**: 41  
**Size**: 817 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Select as AntSelect, Form } from 'antd';
import { useTranslation } from 'react-i18next';

const Languages = [
  'English',
  'Chinese',
  'Spanish',
  'French',
  'German',
  'Japanese',
  'Korean',
  'Vietnamese',
];

const options = Languages.map((x) => ({ label: x, value: x }));

type CrossLanguageItemProps = {
  name?: string | Array<string>;
};

export const CrossLanguageItem = ({
  name = ['prompt_config', 'cross_languages'],
}: CrossLanguageItemProps) => {
  const { t } = useTranslation();

  return (
    <Form.Item
      label={t('chat.crossLanguage')}
      name={name}
      tooltip={t('chat.crossLanguageTip')}
    >
      <AntSelect
        options={options}
        allowClear
        placeholder={t('common.languagePlaceholder')}
        mode="multiple"
      />
    </Form.Item>
  );
};

```

## Overview

**Imports** (2 total):
```typescript
import { Select as AntSelect, Form } from 'antd';
import { useTranslation } from 'react-i18next';
```

**Type Definitions** (1): CrossLanguageItemProps

**Functions/Constants** (3): Languages, options, CrossLanguageItem


## Detailed Component Walkthrough

### `CrossLanguageItem`
**Type**: Function/Component
**Parameters**: `{
  name = ['prompt_config', 'cross_languages'],
}: CrossLanguageItemProps`


## Dependencies and Relationships

**External Dependencies** (2): antd, react-i18next

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_cross-language-item.tsx`, `cross-language-item_test.tsx`