# File Documentation: use-edit-variable.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/invoke-form/use-edit-variable.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,989 bytes (1.94 KB)
- **Lines**: 71
- **Words**: 157
- **Characters**: 1,989
- **Last Modified**: 2025-11-19T02:13:24.616586
- **Extension**: `.ts`

## Original Source

```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useSetSelectedRecord } from '@/hooks/logic-hooks';
import { useCallback, useMemo, useState } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import { INextOperatorForm } from '../../interface';
import { FormSchemaType, VariableFormSchemaType } from './schema';

export const useEditVariableRecord = ({
  form,
}: INextOperatorForm & { form: UseFormReturn<FormSchemaType> }) => {
  const { setRecord, currentRecord } =
    useSetSelectedRecord<VariableFormSchemaType>();

  const { visible, hideModal, showModal } = useSetModalState();
  const [index, setIndex] = useState(-1);
  const variables = useWatch({
    control: form.control,
    name: 'variables',
  });

  const otherThanCurrentQuery = useMemo(() => {
    return variables.filter((item, idx) => idx !== index);
  }, [index, variables]);

  const handleEditRecord = useCallback(
    (record: VariableFormSchemaType) => {
      const variables = form?.getValues('variables') || [];

      const nextVaribales =
        index > -1
          ? variables.toSpliced(index, 1, record)
          : [...variables, record];

      form.setValue('variables', nextVaribales);

      hideModal();
    },
    [form, hideModal, index],
  );

  const handleShowModal = useCallback(
    (idx?: number, record?: VariableFormSchemaType) => {
      setIndex(idx ?? -1);
      setRecord(record ?? ({} as VariableFormSchemaType));
      showModal();
    },
    [setRecord, showModal],
  );

  const handleDeleteRecord = useCallback(
    (idx: number) => {
      const variables = form?.getValues('variables') || [];
      const nextVariables = variables.filter((item, index) => index !== idx);

      form.setValue('variables', nextVariables);
    },
    [form],
  );

  return {
    ok: handleEditRecord,
    currentRecord,
    setRecord,
    visible,
    hideModal,
    showModal: handleShowModal,
    otherThanCurrentQuery,
    handleDeleteRecord,
  };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/invoke-form/use-edit-variable.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useEditVariableRecord
**Imports** (6): @/hooks/common-hooks, @/hooks/logic-hooks, react, react-hook-form, ../../interface, ./schema

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../interface`
- `./schema`
- `@/hooks/common-hooks`
- `@/hooks/logic-hooks`
- `react-hook-form`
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

- Potential test files: `web/src/pages/agent/form/invoke-form/use-edit-variable.ts`, `web/src/pages/agent/form/invoke-form/use-edit-variable.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [use-edit-variable.ts_kw.md](./use-edit-variable.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.155556*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
