# File Documentation: theme-toggle.tsx

## File Metadata
- **Path**: `web/src/components/theme-toggle.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,603 bytes (1.57 KB)
- **Lines**: 49
- **Words**: 180
- **Characters**: 1,603
- **Last Modified**: 2025-11-19T02:13:24.465585
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/theme-toggle.tsx`.

## Structure Analysis

**Exports** (1): ThemeToggle
**Imports** (5): @/constants/common, lucide-react, react, ./theme-provider, ./ui/button

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./theme-provider`
- `./ui/button`
- `@/constants/common`
- `lucide-react`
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

- Potential test files: `web/src/components/theme-toggle.tsx`, `web/src/components/theme-toggle.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [theme-toggle.tsx_kw.md](./theme-toggle.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.523383*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
