# Documentation: theme-toggle.tsx

**Path**: `web/src/components/theme-toggle.tsx`  
**Lines**: 49  
**Size**: 1603 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { ThemeEnum } from '@/constants/common';
import { Moon, Sun } from 'lucide-react';
import { FC, useCallback } from 'react';
import { useIsDarkTheme, useTheme } from './theme-provider';
import { Button } from './ui/button';

const ThemeToggle: FC = () => {
  const { setTheme } = useTheme();
  const isDarkTheme = useIsDarkTheme();
  const handleThemeChange = useCallback(
    (checked: boolean) => {
      setTheme(checked ? ThemeEnum.Dark : ThemeEnum.Light);
    },
    [setTheme],
  );
  return (
    <Button
      type="button"
      onClick={() => handleThemeChange(!isDarkTheme)}
      className="relative inline-flex h-6 w-14 items-center rounded-full  transition-colors p-0.5 border-none focus:border-none bg-bg-card hover:bg-bg-card"
      //   aria-label={isDarkTheme ? 'Switch to light mode' : 'Switch to dark mode'}
    >
      <div className="inline-flex h-full w-full items-center">
        <div
          className={`inline-flex transform items-center justify-center rounded-full  transition-transform ${
            isDarkTheme
              ? '  text-text-disabled h-4 w-5'
              : '  text-text-primary bg-bg-base h-full w-8 flex-1'
          }`}
        >
          <Sun />
        </div>

        <div
          className={`inline-flex  transform items-center justify-center rounded-full  transition-transform ${
            isDarkTheme
              ? ' text-text-primary bg-bg-base h-full w-8 flex-1'
              : 'text-text-disabled h-4 w-5'
          }`}
        >
          <Moon />
        </div>
      </div>
    </Button>
  );
};

export default ThemeToggle;

```

## Overview

**Imports** (5 total):
```typescript
import { ThemeEnum } from '@/constants/common';
import { Moon, Sun } from 'lucide-react';
import { FC, useCallback } from 'react';
import { useIsDarkTheme, useTheme } from './theme-provider';
import { Button } from './ui/button';
```

**React Components** (1): ThemeToggle

**Functions/Constants** (3): ThemeToggle, isDarkTheme, handleThemeChange


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (3): @/constants/common, lucide-react, react
**Relative Imports** (2): ./theme-provider, ./ui/button

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_theme-toggle.tsx`, `theme-toggle_test.tsx`