# File Documentation: create-agent-form.tsx

## File Metadata
- **Path**: `web/src/pages/agents/create-agent-form.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,486 bytes (3.40 KB)
- **Lines**: 127
- **Words**: 295
- **Characters**: 3,486
- **Last Modified**: 2025-11-19T02:13:24.681587
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import { zodResolver } from '@hookform/resolvers/zod';
import { useForm } from 'react-hook-form';
import { z } from 'zod';

import { RAGFlowFormItem } from '@/components/ragflow-form';
import { Card, CardContent } from '@/components/ui/card';
import { Form } from '@/components/ui/form';
import { IModalProps } from '@/interfaces/common';
import { cn } from '@/lib/utils';
import { TagRenameId } from '@/pages/add-knowledge/constant';
import { BrainCircuit, Check, Route } from 'lucide-react';
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { FlowType } from './constant';
import { NameFormField, NameFormSchema } from './name-form-field';

export type CreateAgentFormProps = IModalProps<any> & {
  shouldChooseAgent?: boolean;
};

type FlowTypeCardProps = {
  value?: FlowType;
  onChange?: (value: FlowType) => void;
};
function FlowTypeCards({ value, onChange }: FlowTypeCardProps) {
  const { t } = useTranslation();
  const handleChange = useCallback(
    (value: FlowType) => () => {
      onChange?.(value);
    },
    [onChange],
  );

  return (
    <section className="flex gap-10">
      {Object.values(FlowType).map((val) => {
        const isActive = value === val;
        return (
          <Card
            key={val}
            className={cn('flex-1 rounded-lg  border bg-transparent', {
              'border-text-primary': isActive,
              'border-border-default': !isActive,
            })}
          >
            <CardContent
              onClick={handleChange(val)}
              className={cn(
                'cursor-pointer p-5 text-text-secondary flex justify-between items-center',
                {
                  'text-text-primary': isActive,
                },
              )}
            >
              <div className="flex gap-2">
                {val === FlowType.Agent ? (
                  <BrainCircuit className="size-6" />
                ) : (
                  <Route className="size-6" />
                )}
                <p>
                  {t(
                    `flow.${val === FlowType.Agent ? 'createAgent' : 'createPipeline'}`,
                  )}
                </p>
              </div>
              {isActive && <Check />}
            </CardContent>
          </Card>
        );
      })}
    </section>
  );
}

export const FormSchema = z.object({
  ...NameFormSchema,
  tag: z.string().trim().optional(),
  description: z.string().trim().optional(),
  type: z.nativeEnum(FlowType).optional(),
});

export type FormSchemaType = z.infer<typeof FormSchema>;

export function CreateAgentForm({
  hideModal,
  onOk,
  shouldChooseAgent = false,
}: CreateAgentFormProps) {
  const { t } = useTranslation();

  const form = useForm<FormSchemaType>({
    resolver: zodResolver(FormSchema),
    defaultValues: { name: '', type: FlowType.Agent },
  });

  async function onSubmit(data: FormSchemaType) {
    const ret = await onOk?.(data);
    if (ret) {
      hideModal?.();
    }
  }

  return (
    <Form {...form}>
      <form
        onSubmit={form.handleSubmit(onSubmit)}
        className="space-y-6"
        id={TagRenameId}
      >
        {shouldChooseAgent && (
          <RAGFlowFormItem
            required
            name="type"
            label={t('flow.chooseAgentType')}
          >
            <FlowTypeCards></FlowTypeCards>
          </RAGFlowFormItem>
        )}
        <NameFormField></NameFormField>
      </form>
    </Form>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agents/create-agent-form.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (4): type, FormSchema, type, CreateAgentForm
**Imports** (14): @hookform/resolvers/zod, react-hook-form, zod, @/components/ragflow-form, @/components/ui/card, @/components/ui/form, @/interfaces/common, @/lib/utils, @/pages/add-knowledge/constant, lucide-react, react, react-i18next, ./constant, ./name-form-field

## Detailed Component Breakdown

### Component/Function: `FlowTypeCards`

### Component/Function: `FormSchema`

### Component/Function: `CreateAgentForm`


## Dependencies & Imports

- `./constant`
- `./name-form-field`
- `@/components/ragflow-form`
- `@/components/ui/card`
- `@/components/ui/form`
- `@/interfaces/common`
- `@/lib/utils`
- `@/pages/add-knowledge/constant`
- `@hookform/resolvers/zod`
- `lucide-react`
- `react-hook-form`
- `react-i18next`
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

- Potential test files: `web/src/pages/agents/create-agent-form.tsx`, `web/src/pages/agents/create-agent-form.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

18 keywords identified. See [create-agent-form.tsx_kw.md](./create-agent-form.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.796254*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
