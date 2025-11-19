# File Documentation: app.tsx

## File Metadata
- **Path**: `web/src/app.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,759 bytes (3.67 KB)
- **Lines**: 119
- **Words**: 377
- **Characters**: 3,759
- **Last Modified**: 2025-11-19T02:13:24.044580
- **Extension**: `.tsx`

## Original Source

```tsx
import { Toaster as Sonner } from '@/components/ui/sonner';
import { Toaster } from '@/components/ui/toaster';
import i18n from '@/locales/config';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { App, ConfigProvider, ConfigProviderProps, theme } from 'antd';
import pt_BR from 'antd/lib/locale/pt_BR';
import deDE from 'antd/locale/de_DE';
import enUS from 'antd/locale/en_US';
import ru_RU from 'antd/locale/ru_RU';
import vi_VN from 'antd/locale/vi_VN';
import zhCN from 'antd/locale/zh_CN';
import zh_HK from 'antd/locale/zh_HK';
import dayjs from 'dayjs';
import advancedFormat from 'dayjs/plugin/advancedFormat';
import customParseFormat from 'dayjs/plugin/customParseFormat';
import localeData from 'dayjs/plugin/localeData';
import weekOfYear from 'dayjs/plugin/weekOfYear';
import weekYear from 'dayjs/plugin/weekYear';
import weekday from 'dayjs/plugin/weekday';
import React, { ReactNode, useEffect, useState } from 'react';
import { ThemeProvider, useTheme } from './components/theme-provider';
import { SidebarProvider } from './components/ui/sidebar';
import { TooltipProvider } from './components/ui/tooltip';
import { ThemeEnum } from './constants/common';
import storage from './utils/authorization-util';

dayjs.extend(customParseFormat);
dayjs.extend(advancedFormat);
dayjs.extend(weekday);
dayjs.extend(localeData);
dayjs.extend(weekOfYear);
dayjs.extend(weekYear);

const AntLanguageMap = {
  en: enUS,
  zh: zhCN,
  'zh-TRADITIONAL': zh_HK,
  ru: ru_RU,
  vi: vi_VN,
  'pt-BR': pt_BR,
  de: deDE,
};

if (process.env.NODE_ENV === 'development') {
  const whyDidYouRender = require('@welldone-software/why-did-you-render');
  whyDidYouRender(React, {
    trackAllPureComponents: true,
    trackExtraHooks: [],
    logOnDifferentValues: true,
  });
}

const queryClient = new QueryClient();

type Locale = ConfigProviderProps['locale'];

function Root({ children }: React.PropsWithChildren) {
  const { theme: themeragflow } = useTheme();
  const getLocale = (lng: string) =>
    AntLanguageMap[lng as keyof typeof AntLanguageMap] ?? enUS;

  const [locale, setLocal] = useState<Locale>(getLocale(storage.getLanguage()));

  i18n.on('languageChanged', function (lng: string) {
    storage.setLanguage(lng);
    setLocal(getLocale(lng));
  });

  return (
    <>
      <ConfigProvider
        theme={{
          token: {
            fontFamily: 'Inter',
          },
          algorithm:
            themeragflow === 'dark'
              ? theme.darkAlgorithm
              : theme.defaultAlgorithm,
        }}
        locale={locale}
      >
        <SidebarProvider className="h-full">
          <App>{children}</App>
        </SidebarProvider>
        <Sonner position={'top-right'} expand richColors closeButton></Sonner>
        <Toaster />
      </ConfigProvider>
      {/* <ReactQueryDevtools buttonPosition={'top-left'} initialIsOpen={false} /> */}
    </>
  );
}

const RootProvider = ({ children }: React.PropsWithChildren) => {
  useEffect(() => {
    // Because the language is saved in the backend, a token is required to obtain the api. However, the login page cannot obtain the language through the getUserInfo api, so the language needs to be saved in localstorage.
    const lng = storage.getLanguage();
    if (lng) {
      i18n.changeLanguage(lng);
    }
  }, []);

  return (
    <TooltipProvider>
      <QueryClientProvider client={queryClient}>
        <ThemeProvider
          defaultTheme={ThemeEnum.Dark}
          storageKey="ragflow-ui-theme"
        >
          <Root>{children}</Root>
        </ThemeProvider>
      </QueryClientProvider>
    </TooltipProvider>
  );
};
export function rootContainer(container: ReactNode) {
  return <RootProvider>{container}</RootProvider>;
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/app.tsx`.

Contains 0 class(es) and approximately 5 function(s).

## Structure Analysis

**Exports** (1): rootContainer
**Imports** (25): @/components/ui/sonner, @/components/ui/toaster, @/locales/config, @tanstack/react-query, antd, antd/lib/locale/pt_BR, antd/locale/de_DE, antd/locale/en_US, antd/locale/ru_RU, antd/locale/vi_VN, antd/locale/zh_CN, antd/locale/zh_HK, dayjs, dayjs/plugin/advancedFormat, dayjs/plugin/customParseFormat, dayjs/plugin/localeData, dayjs/plugin/weekOfYear, dayjs/plugin/weekYear, dayjs/plugin/weekday, react

## Detailed Component Breakdown

### Component/Function: `AntLanguageMap`

### Component/Function: `Root`

### Component/Function: `RootProvider`


## Dependencies & Imports

- `./components/theme-provider`
- `./components/ui/sidebar`
- `./components/ui/tooltip`
- `./constants/common`
- `./utils/authorization-util`
- `@/components/ui/sonner`
- `@/components/ui/toaster`
- `@/locales/config`
- `@tanstack/react-query`
- `antd/lib/locale/pt_BR`
- `antd/locale/de_DE`
- `antd/locale/en_US`
- `antd/locale/ru_RU`
- `antd/locale/vi_VN`
- `antd/locale/zh_CN`
- `antd/locale/zh_HK`
- `antd`
- `dayjs/plugin/advancedFormat`
- `dayjs/plugin/customParseFormat`
- `dayjs/plugin/localeData`
- `dayjs/plugin/weekOfYear`
- `dayjs/plugin/weekYear`
- `dayjs/plugin/weekday`
- `dayjs`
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

- Potential test files: `web/src/app.tsx`, `web/src/app.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

19 keywords identified. See [app.tsx_kw.md](./app.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.858587*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
