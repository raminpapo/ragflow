# Documentation: add-variable-modal.tsx

**Path**: `web/src/pages/agent/gobal-variable-sheet/component/add-variable-modal.tsx`  
**Lines**: 135  
**Size**: 3917 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import {
  DynamicForm,
  DynamicFormRef,
  FormFieldConfig,
} from '@/components/dynamic-form';
import { Modal } from '@/components/ui/modal/modal';
import { t } from 'i18next';
import { useEffect, useRef } from 'react';
import { FieldValues } from 'react-hook-form';
import { TypeMaps, TypesWithArray } from '../constant';
import { useHandleForm } from '../hooks/use-form';
import { useObjectFields } from '../hooks/use-object-fields';

export const AddVariableModal = (props: {
  fields?: FormFieldConfig[];
  setFields: (value: any) => void;
  visible?: boolean;
  hideModal: () => void;
  defaultValues?: FieldValues;
  setDefaultValues?: (value: FieldValues) => void;
}) => {
  const {
    fields,
    setFields,
    visible,
    hideModal,
    defaultValues,
    setDefaultValues,
  } = props;

  const { handleSubmit: submitForm, loading } = useHandleForm();

  const { handleCustomValidate, handleCustomSchema, handleRender } =
    useObjectFields();

  const formRef = useRef<DynamicFormRef>(null);

  const handleFieldUpdate = (
    fieldName: string,
    updatedField: Partial<FormFieldConfig>,
  ) => {
    setFields((prevFields: any) =>
      prevFields.map((field: any) =>
        field.name === fieldName ? { ...field, ...updatedField } : field,
      ),
    );
  };

  useEffect(() => {
    const typeField = fields?.find((item) => item.name === 'type');

    if (typeField) {
      typeField.onChange = (value) => {
        handleFieldUpdate('value', {
          type: TypeMaps[value as keyof typeof TypeMaps],
          render: handleRender(value),
          customValidate: handleCustomValidate(value),
          schema: handleCustomSchema(value),
        });
        const values = formRef.current?.getValues();
        // setTimeout(() => {
        switch (value) {
          case TypesWithArray.Boolean:
            setDefaultValues?.({ ...values, value: false });
            break;
          case TypesWithArray.Number:
            setDefaultValues?.({ ...values, value: 0 });
            break;
          case TypesWithArray.Object:
            setDefaultValues?.({ ...values, value: {} });
            break;
          case TypesWithArray.ArrayString:
            setDefaultValues?.({ ...values, value: [''] });
            break;
          case TypesWithArray.ArrayNumber:
            setDefaultValues?.({ ...values, value: [''] });
            break;
          case TypesWithArray.ArrayBoolean:
            setDefaultValues?.({ ...values, value: [false] });
            break;
          case TypesWithArray.ArrayObject:
            setDefaultValues?.({ ...values, value: [] });
            break;
          default:
            setDefaultValues?.({ ...values, value: '' });
            break;
        }
        // }, 0);
      };
    }
  }, [fields]);

  const handleSubmit = async (fieldValue: FieldValues) => {
    await submitForm(fieldValue);
    hideModal();
  };

  return (
    <Modal
      title={t('flow.add') + t('flow.conversationVariable')}
      open={visible || false}
      onCancel={hideModal}
      showfooter={false}
    >
      <DynamicForm.Root
        ref={formRef}
        fields={fields || []}
        onSubmit={(data) => {
          console.log(data);
        }}
        defaultValues={defaultValues}
        onFieldUpdate={handleFieldUpdate}
      >
        <div className="flex items-center justify-end w-full gap-2">
          <DynamicForm.CancelButton
            handleCancel={() => {
              hideModal?.();
            }}
          />
          <DynamicForm.SavingButton
            submitLoading={loading || false}
            buttonText={t('common.ok')}
            submitFunc={(values: FieldValues) => {
              handleSubmit(values);
              // console.log(values);
              // console.log(nodes, edges);
              //   handleOk(values);
            }}
          />
        </div>
      </DynamicForm.Root>
    </Modal>
  );
};

```

## Overview

**Imports** (8 total):
```typescript
import {
import { Modal } from '@/components/ui/modal/modal';
import { t } from 'i18next';
import { useEffect, useRef } from 'react';
import { FieldValues } from 'react-hook-form';
import { TypeMaps, TypesWithArray } from '../constant';
import { useHandleForm } from '../hooks/use-form';
import { useObjectFields } from '../hooks/use-object-fields';
```

**Functions/Constants** (6): AddVariableModal, formRef, handleFieldUpdate, typeField, values, handleSubmit


## Detailed Component Walkthrough

### `AddVariableModal`
**Type**: Function/Component
**Parameters**: `props: {
  fields?: FormFieldConfig[];
  setFields: (value: any`

### `handleFieldUpdate`
**Type**: Function/Component
**Parameters**: `
    fieldName: string,
    updatedField: Partial<FormFieldConfig>,
  `


## Dependencies and Relationships

**External Dependencies** (4): @/components/ui/modal/modal, i18next, react, react-hook-form
**Relative Imports** (3): ../constant, ../hooks/use-form, ../hooks/use-object-fields

**Related Files in `web/src/pages/agent/gobal-variable-sheet/component/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_add-variable-modal.tsx`, `add-variable-modal_test.tsx`