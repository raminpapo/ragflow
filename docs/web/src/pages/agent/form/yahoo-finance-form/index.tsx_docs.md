# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/yahoo-finance-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,392 bytes (3.31 KB)
- **Lines**: 126
- **Words**: 279
- **Characters**: 3,392
- **Last Modified**: 2025-11-19T02:13:24.656587
- **Extension**: `.tsx`

## Original Source

```tsx
import { FormContainer } from '@/components/form-container';
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Switch } from '@/components/ui/switch';
import { useTranslate } from '@/hooks/common-hooks';
import { zodResolver } from '@hookform/resolvers/zod';
import { ReactNode } from 'react';
import { useForm, useFormContext } from 'react-hook-form';
import { z } from 'zod';
import { initialYahooFinanceValues } from '../../constant';
import { useFormValues } from '../../hooks/use-form-values';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { buildOutputList } from '../../utils/build-output-list';
import { FormWrapper } from '../components/form-wrapper';
import { Output } from '../components/output';
import { QueryVariable } from '../components/query-variable';

export const YahooFinanceFormPartialSchema = {
  info: z.boolean(),
  history: z.boolean(),
  financials: z.boolean(),
  balance_sheet: z.boolean(),
  cash_flow_statement: z.boolean(),
  news: z.boolean(),
};

const FormSchema = z.object({
  stock_code: z.string(),
  ...YahooFinanceFormPartialSchema,
});

interface SwitchFormFieldProps {
  name: string;
  label: ReactNode;
}
function SwitchFormField({ name, label }: SwitchFormFieldProps) {
  const form = useFormContext();

  return (
    <FormField
      control={form.control}
      name={name}
      render={({ field }) => (
        <FormItem>
          <FormLabel>{label}</FormLabel>
          <FormControl>
            <Switch
              checked={field.value}
              onCheckedChange={field.onChange}
            ></Switch>
          </FormControl>
          <FormMessage />
        </FormItem>
      )}
    />
  );
}

export function YahooFinanceFormWidgets() {
  const { t } = useTranslate('flow');
  return (
    <>
      <SwitchFormField name="info" label={t('info')}></SwitchFormField>
      <SwitchFormField name="history" label={t('history')}></SwitchFormField>
      <SwitchFormField
        name="financials"
        label={t('financials')}
      ></SwitchFormField>
      <SwitchFormField
        name="balance_sheet"
        label={t('balanceSheet')}
      ></SwitchFormField>

      <SwitchFormField
        name="cash_flow_statement"
        label={t('cashFlowStatement')}
      ></SwitchFormField>

      <SwitchFormField name="news" label={t('news')}></SwitchFormField>
    </>
  );
}

const outputList = buildOutputList(initialYahooFinanceValues.outputs);

const YahooFinanceForm = ({ node }: INextOperatorForm) => {
  const { t } = useTranslate('flow');

  const defaultValues = useFormValues(initialYahooFinanceValues, node);

  const form = useForm<z.infer<typeof FormSchema>>({
    defaultValues,
    resolver: zodResolver(FormSchema),
  });

  useWatchFormChange(node?.id, form);

  return (
    <Form {...form}>
      <FormWrapper>
        <FormContainer>
          <QueryVariable
            name="stock_code"
            label={t('stockCode')}
          ></QueryVariable>
        </FormContainer>
        <FormContainer>
          <YahooFinanceFormWidgets></YahooFinanceFormWidgets>
        </FormContainer>
      </FormWrapper>
      <div className="p-5">
        <Output list={outputList}></Output>
      </div>
    </Form>
  );
};

export default YahooFinanceForm;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/yahoo-finance-form/index.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (3): YahooFinanceFormPartialSchema, YahooFinanceFormWidgets, YahooFinanceForm
**Imports** (15): @/components/form-container, @/components/ui/switch, @/hooks/common-hooks, @hookform/resolvers/zod, react, react-hook-form, zod, ../../constant, ../../hooks/use-form-values, ../../hooks/use-watch-form-change, ../../interface, ../../utils/build-output-list, ../components/form-wrapper, ../components/output, ../components/query-variable

## Detailed Component Breakdown

### Component/Function: `YahooFinanceFormPartialSchema`

### Component/Function: `FormSchema`

### Component/Function: `SwitchFormField`

### Component/Function: `YahooFinanceFormWidgets`

### Component/Function: `YahooFinanceForm`


## Dependencies & Imports

- `../../constant`
- `../../hooks/use-form-values`
- `../../hooks/use-watch-form-change`
- `../../interface`
- `../../utils/build-output-list`
- `../components/form-wrapper`
- `../components/output`
- `../components/query-variable`
- `@/components/form-container`
- `@/components/ui/switch`
- `@/hooks/common-hooks`
- `@hookform/resolvers/zod`
- `react-hook-form`
- `react`
- `zod`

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

- Potential test files: `web/src/pages/agent/form/yahoo-finance-form/index.tsx`, `web/src/pages/agent/form/yahoo-finance-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

18 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.469625*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
