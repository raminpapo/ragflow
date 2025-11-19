# File Documentation: theme-provider.tsx

## File Metadata
- **Path**: `web/src/components/theme-provider.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,675 bytes (1.64 KB)
- **Lines**: 74
- **Words**: 143
- **Characters**: 1,675
- **Last Modified**: 2025-11-19T02:13:24.464584
- **Extension**: `.tsx`

## Original Source

```tsx
import { ThemeEnum } from '@/constants/common';
import React, { createContext, useContext, useEffect, useState } from 'react';

type ThemeProviderProps = {
  children: React.ReactNode;
  defaultTheme?: ThemeEnum;
  storageKey?: string;
};

type ThemeProviderState = {
  theme: ThemeEnum;
  setTheme: (theme: ThemeEnum) => void;
};

const initialState: ThemeProviderState = {
  theme: ThemeEnum.Light,
  setTheme: () => null,
};

const ThemeProviderContext = createContext<ThemeProviderState>(initialState);

export function ThemeProvider({
  children,
  defaultTheme = ThemeEnum.Dark,
  storageKey = 'vite-ui-theme',
  ...props
}: ThemeProviderProps) {
  const [theme, setTheme] = useState<ThemeEnum>(
    () => (localStorage.getItem(storageKey) as ThemeEnum) || defaultTheme,
  );

  useEffect(() => {
    const root = window.document.documentElement;
    root.classList.remove(ThemeEnum.Light, ThemeEnum.Dark);
    localStorage.setItem(storageKey, theme);
    root.classList.add(theme);
  }, [storageKey, theme]);

  return (
    <ThemeProviderContext.Provider
      {...props}
      value={{
        theme,
        setTheme,
      }}
    >
      {children}
    </ThemeProviderContext.Provider>
  );
}

export const useTheme = () => {
  const context = useContext(ThemeProviderContext);

  if (context === undefined)
    throw new Error('useTheme must be used within a ThemeProvider');

  return context;
};

export const useIsDarkTheme = () => {
  const { theme } = useTheme();

  return theme === ThemeEnum.Dark;
};

export function useSwitchToDarkThemeOnMount() {
  const { setTheme } = useTheme();

  useEffect(() => {
    setTheme(ThemeEnum.Dark);
  }, [setTheme]);
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/theme-provider.tsx`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (4): ThemeProvider, useTheme, useIsDarkTheme, useSwitchToDarkThemeOnMount
**Imports** (2): @/constants/common, react

## Detailed Component Breakdown

### Component/Function: `ThemeProviderContext`

### Component/Function: `ThemeProvider`


## Dependencies & Imports

- `@/constants/common`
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

- Potential test files: `web/src/components/theme-provider.tsx`, `web/src/components/theme-provider.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [theme-provider.tsx_kw.md](./theme-provider.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.520103*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
