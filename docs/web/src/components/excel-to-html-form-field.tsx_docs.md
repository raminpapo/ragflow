# File Documentation: excel-to-html-form-field.tsx

## File Metadata
- **Path**: `web/src/components/excel-to-html-form-field.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,503 bytes (1.47 KB)
- **Lines**: 54
- **Words**: 126
- **Characters**: 1,503
- **Last Modified**: 2025-11-19T02:13:24.405584
- **Extension**: `.tsx`

## Original Source

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { useFormContext } from 'react-hook-form';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from './ui/form';
import { Switch } from './ui/switch';

export function ExcelToHtmlFormField() {
  const form = useFormContext();
  const { t } = useTranslate('knowledgeDetails');

  return (
    <FormField
      control={form.control}
      name="parser_config.html4excel"
      render={({ field }) => {
        if (typeof field.value === 'undefined') {
          // default value set
          form.setValue('parser_config.html4excel', false);
        }

        return (
          <FormItem defaultChecked={false} className=" items-center space-y-0 ">
            <div className="flex items-center gap-1">
              <FormLabel
                tooltip={t('html4excelTip')}
                className="text-sm text-text-secondary whitespace-break-spaces w-1/4"
              >
                {t('html4excel')}
              </FormLabel>
              <div className="w-3/4">
                <FormControl>
                  <Switch
                    checked={field.value}
                    onCheckedChange={field.onChange}
                  ></Switch>
                </FormControl>
              </div>
            </div>
            <div className="flex pt-1">
              <div className="w-1/4"></div>
              <FormMessage />
            </div>
          </FormItem>
        );
      }}
    />
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/excel-to-html-form-field.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ExcelToHtmlFormField
**Imports** (3): @/hooks/common-hooks, react-hook-form, ./ui/switch

## Detailed Component Breakdown

### Component/Function: `ExcelToHtmlFormField`


## Dependencies & Imports

- `./ui/switch`
- `@/hooks/common-hooks`
- `react-hook-form`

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

- Potential test files: `web/src/components/excel-to-html-form-field.tsx`, `web/src/components/excel-to-html-form-field.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [excel-to-html-form-field.tsx_kw.md](./excel-to-html-form-field.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.012004*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
