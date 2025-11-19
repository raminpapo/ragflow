# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/user-setting/setting-model/langfuse/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,223 bytes (2.17 KB)
- **Lines**: 70
- **Words**: 168
- **Characters**: 2,223
- **Last Modified**: 2025-11-19T02:13:24.825588
- **Extension**: `.tsx`

## Original Source

```tsx
import SvgIcon from '@/components/svg-icon';
import { Button } from '@/components/ui/button';
import {
  Card,
  CardDescription,
  CardHeader,
  CardTitle,
} from '@/components/ui/card';
import { useFetchLangfuseConfig } from '@/hooks/user-setting-hooks';
import { Eye, Settings2 } from 'lucide-react';
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { LangfuseConfigurationDialog } from './langfuse-configuration-dialog';
import { useSaveLangfuseConfiguration } from './use-save-langfuse-configuration';

export function LangfuseCard() {
  const {
    saveLangfuseConfigurationOk,
    showSaveLangfuseConfigurationModal,
    hideSaveLangfuseConfigurationModal,
    saveLangfuseConfigurationVisible,
    loading,
  } = useSaveLangfuseConfiguration();
  const { t } = useTranslation();
  const { data } = useFetchLangfuseConfig();

  const handleView = useCallback(() => {
    window.open(
      `https://cloud.langfuse.com/project/${data?.project_id}`,
      '_blank',
    );
  }, [data?.project_id]);

  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex justify-between">
          <div className="flex items-center gap-4">
            <SvgIcon name={'langfuse'} width={24} height={24}></SvgIcon>
            Langfuse
          </div>
          <div className="flex gap-4 items-center">
            {data && (
              <Button variant={'outline'} size={'sm'} onClick={handleView}>
                <Eye /> {t('setting.view')}
              </Button>
            )}
            <Button
              size={'sm'}
              onClick={showSaveLangfuseConfigurationModal}
              className="bg-blue-500 hover:bg-blue-400"
            >
              <Settings2 />
              {t('setting.configuration')}
            </Button>
          </div>
        </CardTitle>
        <CardDescription>{t('setting.langfuseDescription')}</CardDescription>
      </CardHeader>
      {saveLangfuseConfigurationVisible && (
        <LangfuseConfigurationDialog
          hideModal={hideSaveLangfuseConfigurationModal}
          onOk={saveLangfuseConfigurationOk}
          loading={loading}
        ></LangfuseConfigurationDialog>
      )}
    </Card>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/user-setting/setting-model/langfuse/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): LangfuseCard
**Imports** (8): @/components/svg-icon, @/components/ui/button, @/hooks/user-setting-hooks, lucide-react, react, react-i18next, ./langfuse-configuration-dialog, ./use-save-langfuse-configuration

## Detailed Component Breakdown

### Component/Function: `LangfuseCard`


## Dependencies & Imports

- `./langfuse-configuration-dialog`
- `./use-save-langfuse-configuration`
- `@/components/svg-icon`
- `@/components/ui/button`
- `@/hooks/user-setting-hooks`
- `lucide-react`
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

- Potential test files: `web/src/pages/user-setting/setting-model/langfuse/index.tsx`, `web/src/pages/user-setting/setting-model/langfuse/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.214804*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
