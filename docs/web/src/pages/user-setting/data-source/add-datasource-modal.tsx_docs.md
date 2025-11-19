# File Documentation: add-datasource-modal.tsx

## File Metadata
- **Path**: `web/src/pages/user-setting/data-source/add-datasource-modal.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,446 bytes (2.39 KB)
- **Lines**: 86
- **Words**: 201
- **Characters**: 2,446
- **Last Modified**: 2025-11-19T02:13:24.810588
- **Extension**: `.tsx`

## Original Source

```tsx
import { DynamicForm, FormFieldConfig } from '@/components/dynamic-form';
import { Modal } from '@/components/ui/modal/modal';
import { IModalProps } from '@/interfaces/common';
import { useEffect, useState } from 'react';
import { FieldValues } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import {
  DataSourceFormBaseFields,
  DataSourceFormDefaultValues,
  DataSourceFormFields,
} from './contant';
import { IDataSorceInfo } from './interface';

const AddDataSourceModal = ({
  visible,
  hideModal,
  loading,
  sourceData,
  onOk,
}: IModalProps<FieldValues> & { sourceData?: IDataSorceInfo }) => {
  const { t } = useTranslation();
  const [fields, setFields] = useState<FormFieldConfig[]>([]);

  useEffect(() => {
    if (sourceData) {
      setFields([
        ...DataSourceFormBaseFields,
        ...DataSourceFormFields[
          sourceData.id as keyof typeof DataSourceFormFields
        ],
      ] as FormFieldConfig[]);
    }
  }, [sourceData]);

  const handleOk = async (values?: FieldValues) => {
    await onOk?.(values);
    hideModal?.();
  };

  return (
    <Modal
      title={
        <div className="flex flex-col gap-4">
          <div className="size-6">{sourceData?.icon}</div>
          {t('setting.addDataSourceModalTital', { name: sourceData?.name })}
        </div>
      }
      open={visible || false}
      onOpenChange={(open) => !open && hideModal?.()}
      // onOk={() => handleOk()}
      okText={t('common.confirm')}
      cancelText={t('common.cancel')}
      footer={<div className="p-4"></div>}
    >
      <DynamicForm.Root
        fields={fields}
        onSubmit={(data) => {
          console.log(data);
        }}
        defaultValues={
          DataSourceFormDefaultValues[
            sourceData?.id as keyof typeof DataSourceFormDefaultValues
          ] as FieldValues
        }
      >
        <div className=" absolute bottom-0 right-0 left-0 flex items-center justify-end w-full gap-2 py-6 px-6">
          <DynamicForm.CancelButton
            handleCancel={() => {
              hideModal?.();
            }}
          />
          <DynamicForm.SavingButton
            submitLoading={loading || false}
            buttonText={t('common.confirm')}
            submitFunc={(values: FieldValues) => {
              handleOk(values);
            }}
          />
        </div>
      </DynamicForm.Root>
    </Modal>
  );
};

export default AddDataSourceModal;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/user-setting/data-source/add-datasource-modal.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): AddDataSourceModal
**Imports** (7): @/components/dynamic-form, @/components/ui/modal/modal, @/interfaces/common, react, react-hook-form, react-i18next, ./interface

## Detailed Component Breakdown

### Component/Function: `AddDataSourceModal`


## Dependencies & Imports

- `./interface`
- `@/components/dynamic-form`
- `@/components/ui/modal/modal`
- `@/interfaces/common`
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

- Potential test files: `web/src/pages/user-setting/data-source/add-datasource-modal.tsx`, `web/src/pages/user-setting/data-source/add-datasource-modal.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [add-datasource-modal.tsx_kw.md](./add-datasource-modal.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.063094*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
