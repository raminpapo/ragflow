# Documentation: use-edit-query.ts

**Path**: `web/src/pages/agent/form/begin-form/use-edit-query.ts`  
**Lines**: 68  
**Size**: 1868 bytes  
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
import { BeginQuery, INextOperatorForm } from '../../interface';

export const useEditQueryRecord = ({
  form,
}: INextOperatorForm & { form: UseFormReturn }) => {
  const { setRecord, currentRecord } = useSetSelectedRecord<BeginQuery>();
  const { visible, hideModal, showModal } = useSetModalState();
  const [index, setIndex] = useState(-1);
  const inputs: BeginQuery[] = useWatch({
    control: form.control,
    name: 'inputs',
  });

  const otherThanCurrentQuery = useMemo(() => {
    return inputs.filter((item, idx) => idx !== index);
  }, [index, inputs]);

  const handleEditRecord = useCallback(
    (record: BeginQuery) => {
      const inputs: BeginQuery[] = form?.getValues('inputs') || [];

      const nextQuery: BeginQuery[] =
        index > -1 ? inputs.toSpliced(index, 1, record) : [...inputs, record];

      form.setValue('inputs', nextQuery);

      hideModal();
    },
    [form, hideModal, index],
  );

  const handleShowModal = useCallback(
    (idx?: number, record?: BeginQuery) => {
      setIndex(idx ?? -1);
      setRecord(record ?? ({} as BeginQuery));
      showModal();
    },
    [setRecord, showModal],
  );

  const handleDeleteRecord = useCallback(
    (idx: number) => {
      const inputs = form?.getValues('inputs') || [];
      const nextInputs = inputs.filter(
        (item: BeginQuery, index: number) => index !== idx,
      );

      form.setValue('inputs', nextInputs);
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

**Imports** (5 total):
```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useSetSelectedRecord } from '@/hooks/logic-hooks';
import { useCallback, useMemo, useState } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import { BeginQuery, INextOperatorForm } from '../../interface';
```

**Functions/Constants** (10): useEditQueryRecord, inputs, otherThanCurrentQuery, handleEditRecord, inputs, nextQuery, handleShowModal, handleDeleteRecord, inputs, nextInputs


## Detailed Component Walkthrough

### `useEditQueryRecord`
**Type**: Function/Component
**Parameters**: `{
  form,
}: INextOperatorForm & { form: UseFormReturn }`


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/common-hooks, @/hooks/logic-hooks, react, react-hook-form
**Relative Imports** (1): ../../interface

**Related Files in `web/src/pages/agent/form/begin-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-edit-query.ts`, `use-edit-query_test.ts`