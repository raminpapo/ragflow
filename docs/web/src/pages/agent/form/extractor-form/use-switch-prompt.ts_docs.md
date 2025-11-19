# File Documentation: use-switch-prompt.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/extractor-form/use-switch-prompt.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,936 bytes (1.89 KB)
- **Lines**: 70
- **Words**: 168
- **Characters**: 1,936
- **Last Modified**: 2025-11-19T02:13:24.612586
- **Extension**: `.ts`

## Original Source

```typescript
import { LlmSettingSchema } from '@/components/llm-setting-items/next';
import { useSetModalState } from '@/hooks/common-hooks';
import { useCallback, useRef } from 'react';
import { UseFormReturn } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';

export const FormSchema = z.object({
  field_name: z.string(),
  sys_prompt: z.string(),
  prompts: z.string().optional(),
  ...LlmSettingSchema,
});

export type ExtractorFormSchemaType = z.infer<typeof FormSchema>;

export function useSwitchPrompt(form: UseFormReturn<ExtractorFormSchemaType>) {
  const { visible, showModal, hideModal } = useSetModalState();
  const { t } = useTranslation();
  const previousFieldNames = useRef<string[]>([form.getValues('field_name')]);

  const setPromptValue = useCallback(
    (field: keyof ExtractorFormSchemaType, key: string, value: string) => {
      form.setValue(field, t(`flow.prompts.${key}.${value}`), {
        shouldDirty: true,
        shouldValidate: true,
      });
    },
    [form, t],
  );

  const handleFieldNameChange = useCallback(
    (value: string) => {
      if (value) {
        const names = previousFieldNames.current;
        if (names.length > 1) {
          names.shift();
        }
        names.push(value);
        showModal();
      }
    },
    [showModal],
  );

  const confirmSwitch = useCallback(() => {
    const value = form.getValues('field_name');
    setPromptValue('sys_prompt', 'system', value);
    setPromptValue('prompts', 'user', value);
  }, [form, setPromptValue]);

  const cancelSwitch = useCallback(() => {
    const previousValue = previousFieldNames.current.at(-2);
    if (previousValue) {
      form.setValue('field_name', previousValue, {
        shouldDirty: true,
        shouldValidate: true,
      });
    }
  }, [form]);

  return {
    handleFieldNameChange,
    confirmSwitch,
    hideModal,
    visible,
    cancelSwitch,
  };
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/extractor-form/use-switch-prompt.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (3): FormSchema, type, useSwitchPrompt
**Imports** (6): @/components/llm-setting-items/next, @/hooks/common-hooks, react, react-hook-form, react-i18next, zod

## Detailed Component Breakdown

### Component/Function: `FormSchema`


## Dependencies & Imports

- `@/components/llm-setting-items/next`
- `@/hooks/common-hooks`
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

- Potential test files: `web/src/pages/agent/form/extractor-form/use-switch-prompt.ts`, `web/src/pages/agent/form/extractor-form/use-switch-prompt.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

14 keywords identified. See [use-switch-prompt.ts_kw.md](./use-switch-prompt.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.122445*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
