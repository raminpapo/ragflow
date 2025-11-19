# Documentation: use-edit-variable.ts

**Path**: `web/src/pages/agent/form/invoke-form/use-edit-variable.ts`  
**Lines**: 71  
**Size**: 1989 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (6 total):
```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useSetSelectedRecord } from '@/hooks/logic-hooks';
import { useCallback, useMemo, useState } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import { INextOperatorForm } from '../../interface';
import { FormSchemaType, VariableFormSchemaType } from './schema';
```

**Functions/Constants** (10): useEditVariableRecord, variables, otherThanCurrentQuery, handleEditRecord, variables, nextVaribales, handleShowModal, handleDeleteRecord, variables, nextVariables


## Detailed Component Walkthrough

### `useEditVariableRecord`
**Type**: Function/Component
**Parameters**: `{
  form,
}: INextOperatorForm & { form: UseFormReturn<FormSchemaType> }`


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/common-hooks, @/hooks/logic-hooks, react, react-hook-form
**Relative Imports** (2): ../../interface, ./schema

**Related Files in `web/src/pages/agent/form/invoke-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-edit-variable.ts`, `use-edit-variable_test.ts`