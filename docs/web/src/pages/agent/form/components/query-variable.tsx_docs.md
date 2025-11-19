# File Documentation: query-variable.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/components/query-variable.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,869 bytes (1.83 KB)
- **Lines**: 79
- **Words**: 149
- **Characters**: 1,869
- **Last Modified**: 2025-11-19T02:13:24.605586
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { ReactNode } from 'react';
import { useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { JsonSchemaDataType } from '../../constant';
import { useFilterQueryVariableOptionsByTypes } from '../../hooks/use-get-begin-query';
import { GroupedSelectWithSecondaryMenu } from './select-with-secondary-menu';

type QueryVariableProps = {
  name?: string;
  types?: JsonSchemaDataType[];
  label?: ReactNode;
  hideLabel?: boolean;
  className?: string;
  onChange?: (value: string) => void;
  pureQuery?: boolean;
  value?: string;
};

export function QueryVariable({
  name = 'query',
  types = [],
  label,
  hideLabel = false,
  className,
  onChange,
  pureQuery = false,
  value,
}: QueryVariableProps) {
  const { t } = useTranslation();
  const form = useFormContext();

  const finalOptions = useFilterQueryVariableOptionsByTypes(types);

  const renderWidget = (
    value?: string,
    handleChange?: (value: string) => void,
  ) => (
    <GroupedSelectWithSecondaryMenu
      options={finalOptions}
      value={value}
      onChange={(val) => {
        handleChange?.(val);
        onChange?.(val);
      }}
      // allowClear
      types={types}
    ></GroupedSelectWithSecondaryMenu>
  );

  if (pureQuery) {
    renderWidget(value, onChange);
  }

  return (
    <FormField
      control={form.control}
      name={name}
      render={({ field }) => (
        <FormItem className={className}>
          {hideLabel || label || (
            <FormLabel tooltip={t('flow.queryTip')}>
              {t('flow.query')}
            </FormLabel>
          )}
          <FormControl>{renderWidget(field.value, field.onChange)}</FormControl>
          <FormMessage />
        </FormItem>
      )}
    />
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/components/query-variable.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): QueryVariable
**Imports** (6): react, react-hook-form, react-i18next, ../../constant, ../../hooks/use-get-begin-query, ./select-with-secondary-menu

## Detailed Component Breakdown

### Component/Function: `QueryVariable`


## Dependencies & Imports

- `../../constant`
- `../../hooks/use-get-begin-query`
- `./select-with-secondary-menu`
- `react-hook-form`
- `react-i18next`
- `react`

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

- Potential test files: `web/src/pages/agent/form/components/query-variable.tsx`, `web/src/pages/agent/form/components/query-variable.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [query-variable.tsx_kw.md](./query-variable.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.068186*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
