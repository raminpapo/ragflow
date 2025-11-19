# File Documentation: constant.ts

## File Metadata
- **Path**: `web/src/pages/agent/gobal-variable-sheet/constant.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,021 bytes (1.97 KB)
- **Lines**: 74
- **Words**: 171
- **Characters**: 2,021
- **Last Modified**: 2025-11-19T02:13:24.657587
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/gobal-variable-sheet/constant.ts`.

## Structure Analysis

**Exports** (4): enum, GlobalFormFields, GlobalVariableFormDefaultValues, TypeMaps
**Imports** (3): @/components/dynamic-form, @/utils/component-util, i18next

## Detailed Component Breakdown

### Component/Function: `TypesWithoutArray`

### Component/Function: `TypesWithArray`

### Component/Function: `GlobalFormFields`

### Component/Function: `GlobalVariableFormDefaultValues`

### Component/Function: `TypeMaps`


## Dependencies & Imports

- `@/components/dynamic-form`
- `@/utils/component-util`
- `i18next`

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

- Potential test files: `web/src/pages/agent/gobal-variable-sheet/constant.ts`, `web/src/pages/agent/gobal-variable-sheet/constant.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [constant.ts_kw.md](./constant.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.478328*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
