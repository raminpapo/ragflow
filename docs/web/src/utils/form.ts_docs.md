# File Documentation: form.ts

## File Metadata
- **Path**: `web/src/utils/form.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,866 bytes (1.82 KB)
- **Lines**: 67
- **Words**: 167
- **Characters**: 1,866
- **Last Modified**: 2025-11-19T02:13:24.856589
- **Extension**: `.ts`

## Original Source

```typescript
import { variableEnabledFieldMap } from '@/constants/chat';
import { TFunction } from 'i18next';
import { camelCase } from 'lodash';
import omit from 'lodash/omit';

// chat model setting and generate operator
export const excludeUnEnabledVariables = (
  values: any = {},
  prefix = 'llm_setting.',
) => {
  const unEnabledFields: Array<keyof typeof variableEnabledFieldMap> =
    Object.keys(variableEnabledFieldMap).filter((key) => !values[key]) as Array<
      keyof typeof variableEnabledFieldMap
    >;

  return unEnabledFields.map(
    (key) => `${prefix}${variableEnabledFieldMap[key]}`,
  );
};

// chat model setting and generate operator
export const removeUselessFieldsFromValues = (values: any, prefix?: string) => {
  const nextValues: any = omit(values, [
    ...Object.keys(variableEnabledFieldMap),
    'parameter',
    ...excludeUnEnabledVariables(values, prefix),
  ]);

  return nextValues;
};

export function buildOptions(
  data: Record<string, any>,
  t?: TFunction<['translation', ...string[]], undefined>,
  prefix?: string,
  camel: boolean = false,
) {
  if (t) {
    return Object.values(data).map((val) => ({
      label: t(
        `${prefix ? prefix + '.' : ''}${typeof val === 'string' ? (camel ? camelCase(val) : val.toLowerCase()) : val}`,
      ),
      value: val,
    }));
  }
  return Object.values(data).map((val) => ({ label: val, value: val }));
}

export function setLLMSettingEnabledValues(
  initialLlmSetting?: Record<string, any>,
) {
  const values = Object.keys(variableEnabledFieldMap).reduce<
    Record<string, boolean>
  >((pre, field) => {
    pre[field] =
      initialLlmSetting === undefined
        ? false
        : !!initialLlmSetting[
            variableEnabledFieldMap[
              field as keyof typeof variableEnabledFieldMap
            ]
          ];
    return pre;
  }, {});
  return values;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/utils/form.ts`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (4): excludeUnEnabledVariables, removeUselessFieldsFromValues, buildOptions, setLLMSettingEnabledValues
**Imports** (4): @/constants/chat, i18next, lodash, lodash/omit

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/constants/chat`
- `i18next`
- `lodash/omit`
- `lodash`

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

- Potential test files: `web/src/utils/form.ts`, `web/src/utils/form.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [form.ts_kw.md](./form.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.456775*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
