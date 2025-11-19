# File Documentation: excel-to-html.tsx

## File Metadata
- **Path**: `web/src/components/excel-to-html.tsx`
- **Type**: TypeScript React Component
- **Size**: 439 bytes (0.43 KB)
- **Lines**: 20
- **Words**: 39
- **Characters**: 439
- **Last Modified**: 2025-11-19T02:13:24.406584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/excel-to-html.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ExcelToHtml
**Imports** (2): @/hooks/common-hooks, antd

## Detailed Component Breakdown

### Component/Function: `ExcelToHtml`


## Dependencies & Imports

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

- Potential test files: `web/src/components/excel-to-html.tsx`, `web/src/components/excel-to-html.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [excel-to-html.tsx_kw.md](./excel-to-html.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.014014*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
