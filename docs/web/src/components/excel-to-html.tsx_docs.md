# Documentation: excel-to-html.tsx

**Path**: `web/src/components/excel-to-html.tsx`  
**Lines**: 20  
**Size**: 439 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Switch } from 'antd';

const ExcelToHtml = () => {
  const { t } = useTranslate('knowledgeDetails');
  return (
    <Form.Item
      name={['parser_config', 'html4excel']}
      label={t('html4excel')}
      initialValue={false}
      valuePropName="checked"
      tooltip={t('html4excelTip')}
    >
      <Switch />
    </Form.Item>
  );
};

export default ExcelToHtml;

```

## Overview

**Imports** (2 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Switch } from 'antd';
```

**Functions/Constants** (1): ExcelToHtml


## Detailed Component Walkthrough

### `ExcelToHtml`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/common-hooks, antd

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_excel-to-html.tsx`, `excel-to-html_test.tsx`