# File Documentation: use-build-logical-options.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/variable-assigner-form/use-build-logical-options.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,640 bytes (1.60 KB)
- **Lines**: 60
- **Words**: 93
- **Characters**: 1,640
- **Last Modified**: 2025-11-19T02:13:24.654587
- **Extension**: `.ts`

## Original Source

```typescript
import { buildOptions } from '@/utils/form';
import { camelCase } from 'lodash';
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import {
  JsonSchemaDataType,
  VariableAssignerLogicalArrayOperator,
  VariableAssignerLogicalNumberOperator,
  VariableAssignerLogicalNumberOperatorLabelMap,
  VariableAssignerLogicalOperator,
} from '../../constant';

export function useBuildLogicalOptions() {
  const { t } = useTranslation();

  const buildVariableAssignerLogicalOptions = useCallback(
    (record: Record<string, any>) => {
      return buildOptions(
        record,
        t,
        'flow.variableAssignerLogicalOperatorOptions',
        true,
      );
    },
    [t],
  );

  const buildLogicalOptions = useCallback(
    (type: string) => {
      if (
        type?.toLowerCase().startsWith(JsonSchemaDataType.Array.toLowerCase())
      ) {
        return buildVariableAssignerLogicalOptions(
          VariableAssignerLogicalArrayOperator,
        );
      }

      if (type === JsonSchemaDataType.Number) {
        return Object.values(VariableAssignerLogicalNumberOperator).map(
          (val) => ({
            label: t(
              `flow.variableAssignerLogicalOperatorOptions.${camelCase(VariableAssignerLogicalNumberOperatorLabelMap[val as keyof typeof VariableAssignerLogicalNumberOperatorLabelMap] || val)}`,
            ),
            value: val,
          }),
        );
      }

      return buildVariableAssignerLogicalOptions(
        VariableAssignerLogicalOperator,
      );
    },
    [buildVariableAssignerLogicalOptions, t],
  );

  return {
    buildLogicalOptions,
  };
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/variable-assigner-form/use-build-logical-options.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useBuildLogicalOptions
**Imports** (4): @/utils/form, lodash, react, react-i18next

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/utils/form`
- `lodash`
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

- Potential test files: `web/src/pages/agent/form/variable-assigner-form/use-build-logical-options.ts`, `web/src/pages/agent/form/variable-assigner-form/use-build-logical-options.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [use-build-logical-options.ts_kw.md](./use-build-logical-options.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.458063*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
