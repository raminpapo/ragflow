# File Documentation: use-build-operator-options.tsx

## File Metadata
- **Path**: `web/src/hooks/logic-hooks/use-build-operator-options.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,274 bytes (1.24 KB)
- **Lines**: 49
- **Words**: 110
- **Characters**: 1,274
- **Last Modified**: 2025-11-19T02:13:24.487585
- **Extension**: `.tsx`

## Original Source

```tsx
import { IconFont } from '@/components/icon-font';
import { ComparisonOperator, SwitchOperatorOptions } from '@/constants/agent';
import { cn } from '@/lib/utils';
import { useMemo } from 'react';
import { useTranslation } from 'react-i18next';

export const LogicalOperatorIcon = function OperatorIcon({
  icon,
  value,
}: Omit<(typeof SwitchOperatorOptions)[0], 'label'>) {
  if (typeof icon === 'string') {
    return (
      <IconFont
        name={icon}
        className={cn('size-4', {
          'rotate-180': value === ComparisonOperator.GreatThan,
        })}
      ></IconFont>
    );
  }
  return icon;
};

export function useBuildSwitchOperatorOptions(
  subset: ComparisonOperator[] = [],
) {
  const { t } = useTranslation();

  const switchOperatorOptions = useMemo(() => {
    const filteredOptions =
      subset.length > 0
        ? SwitchOperatorOptions.filter((x) => subset.some((y) => y === x.value))
        : SwitchOperatorOptions;

    return filteredOptions.map((x) => ({
      value: x.value,
      icon: (
        <LogicalOperatorIcon
          icon={x.icon}
          value={x.value}
        ></LogicalOperatorIcon>
      ),
      label: t(`flow.switchOperatorOptions.${x.label}`),
    }));
  }, [subset, t]);

  return switchOperatorOptions;
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/hooks/logic-hooks/use-build-operator-options.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): LogicalOperatorIcon, useBuildSwitchOperatorOptions
**Imports** (5): @/components/icon-font, @/constants/agent, @/lib/utils, react, react-i18next

## Detailed Component Breakdown

### Component/Function: `LogicalOperatorIcon`

### Component/Function: `OperatorIcon`


## Dependencies & Imports

- `@/components/icon-font`
- `@/constants/agent`
- `@/lib/utils`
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

- Potential test files: `web/src/hooks/logic-hooks/use-build-operator-options.tsx`, `web/src/hooks/logic-hooks/use-build-operator-options.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [use-build-operator-options.tsx_kw.md](./use-build-operator-options.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.854065*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
