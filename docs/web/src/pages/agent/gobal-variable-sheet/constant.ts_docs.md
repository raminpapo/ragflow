# Documentation: constant.ts

**Path**: `web/src/pages/agent/gobal-variable-sheet/constant.ts`  
**Lines**: 74  
**Size**: 2021 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { FormFieldConfig, FormFieldType } from '@/components/dynamic-form';
import { buildSelectOptions } from '@/utils/component-util';
import { t } from 'i18next';
// const TypesWithoutArray = Object.values(JsonSchemaDataType).filter(
//   (item) => item !== JsonSchemaDataType.Array,
// );
// const TypesWithArray = [
//   ...TypesWithoutArray,
//   ...TypesWithoutArray.map((item) => `array<${item}>`),
// ];

export enum TypesWithArray {
  String = 'string',
  Number = 'number',
  Boolean = 'boolean',
  Object = 'object',
  ArrayString = 'array<string>',
  ArrayNumber = 'array<number>',
  ArrayBoolean = 'array<boolean>',
  ArrayObject = 'array<object>',
}

export const GlobalFormFields = [
  {
    label: t('flow.name'),
    name: 'name',
    placeholder: t('common.namePlaceholder'),
    required: true,
    validation: {
      pattern: /^[a-zA-Z_]+$/,
      message: t('flow.variableNameMessage'),
    },
    type: FormFieldType.Text,
  },
  {
    label: t('flow.type'),
    name: 'type',
    placeholder: '',
    required: true,
    type: FormFieldType.Select,
    options: buildSelectOptions(Object.values(TypesWithArray)),
  },
  {
    label: t('flow.defaultValue'),
    name: 'value',
    placeholder: '',
    type: FormFieldType.Textarea,
  },
  {
    label: t('flow.description'),
    name: 'description',
    placeholder: t('flow.variableDescription'),
    type: FormFieldType.Textarea,
  },
] as FormFieldConfig[];

export const GlobalVariableFormDefaultValues = {
  name: '',
  type: TypesWithArray.String,
  value: '',
  description: '',
};

export const TypeMaps = {
  [TypesWithArray.String]: FormFieldType.Textarea,
  [TypesWithArray.Number]: FormFieldType.Number,
  [TypesWithArray.Boolean]: FormFieldType.Checkbox,
  [TypesWithArray.Object]: FormFieldType.Textarea,
  [TypesWithArray.ArrayString]: FormFieldType.Textarea,
  [TypesWithArray.ArrayNumber]: FormFieldType.Textarea,
  [TypesWithArray.ArrayBoolean]: FormFieldType.Textarea,
  [TypesWithArray.ArrayObject]: FormFieldType.Textarea,
};

```

## Overview

**Imports** (3 total):
```typescript
import { FormFieldConfig, FormFieldType } from '@/components/dynamic-form';
import { buildSelectOptions } from '@/utils/component-util';
import { t } from 'i18next';
```

**Functions/Constants** (5): TypesWithoutArray, TypesWithArray, GlobalFormFields, GlobalVariableFormDefaultValues, TypeMaps


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (3): @/components/dynamic-form, @/utils/component-util, i18next

**Related Files in `web/src/pages/agent/gobal-variable-sheet/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_constant.ts`, `constant_test.ts`