# File Documentation: use-edit-query.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/begin-form/use-edit-query.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,868 bytes (1.82 KB)
- **Lines**: 68
- **Words**: 157
- **Characters**: 1,868
- **Last Modified**: 2025-11-19T02:13:24.593586
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/begin-form/use-edit-query.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useEditQueryRecord
**Imports** (5): @/hooks/common-hooks, @/hooks/logic-hooks, react, react-hook-form, ../../interface

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../interface`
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

- Potential test files: `web/src/pages/agent/form/begin-form/use-edit-query.ts`, `web/src/pages/agent/form/begin-form/use-edit-query.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [use-edit-query.ts_kw.md](./use-edit-query.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.944548*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
