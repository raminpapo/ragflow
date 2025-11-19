# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/yahoo-finance-form/index.tsx`  
**Lines**: 126  
**Size**: 3392 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (16 total):
```typescript
import { FormContainer } from '@/components/form-container';
import {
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
... and 1 more imports
```

**Interfaces** (1): SwitchFormFieldProps

**Functions/Constants** (9): YahooFinanceFormPartialSchema, FormSchema, SwitchFormField, form, YahooFinanceFormWidgets, outputList, YahooFinanceForm, defaultValues, form


## Detailed Component Walkthrough

### `SwitchFormField`
**Type**: Function/Component
**Parameters**: `{ name, label }: SwitchFormFieldProps`

### `YahooFinanceFormWidgets`
**Type**: Function/Component

### `YahooFinanceForm`
**Type**: Function/Component
**Parameters**: `{ node }: INextOperatorForm`


## Dependencies and Relationships

**External Dependencies** (7): @/components/form-container, @/components/ui/switch, @/hooks/common-hooks, @hookform/resolvers/zod, react, react-hook-form, zod
**Relative Imports** (8): ../../constant, ../../hooks/use-form-values, ../../hooks/use-watch-form-change, ../../interface, ../../utils/build-output-list, ../components/form-wrapper, ../components/output, ../components/query-variable

**Related Files in `web/src/pages/agent/form/yahoo-finance-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`