# Documentation: use-build-operator-options.tsx

**Path**: `web/src/hooks/logic-hooks/use-build-operator-options.tsx`  
**Lines**: 49  
**Size**: 1274 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (5 total):
```typescript
import { IconFont } from '@/components/icon-font';
import { ComparisonOperator, SwitchOperatorOptions } from '@/constants/agent';
import { cn } from '@/lib/utils';
import { useMemo } from 'react';
import { useTranslation } from 'react-i18next';
```

**Functions/Constants** (5): LogicalOperatorIcon, OperatorIcon, useBuildSwitchOperatorOptions, switchOperatorOptions, filteredOptions


## Detailed Component Walkthrough

### `OperatorIcon`
**Type**: Function/Component
**Parameters**: `{
  icon,
  value,
}: Omit<(typeof SwitchOperatorOptions`

### `useBuildSwitchOperatorOptions`
**Type**: Function/Component
**Parameters**: `
  subset: ComparisonOperator[] = [],
`


## Dependencies and Relationships

**External Dependencies** (5): @/components/icon-font, @/constants/agent, @/lib/utils, react, react-i18next

**Related Files in `web/src/hooks/logic-hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-build-operator-options.tsx`, `use-build-operator-options_test.tsx`