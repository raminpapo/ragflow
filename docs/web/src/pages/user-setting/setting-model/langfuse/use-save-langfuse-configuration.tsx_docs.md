# Documentation: use-save-langfuse-configuration.tsx

**Path**: `web/src/pages/user-setting/setting-model/langfuse/use-save-langfuse-configuration.tsx`  
**Lines**: 34  
**Size**: 1066 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { useSetModalState } from '@/hooks/common-hooks';
import { useSetLangfuseConfig } from '@/hooks/user-setting-hooks';
import { ISetLangfuseConfigRequestBody } from '@/interfaces/request/system';
import { useCallback } from 'react';

export const useSaveLangfuseConfiguration = () => {
  const {
    visible: saveLangfuseConfigurationVisible,
    hideModal: hideSaveLangfuseConfigurationModal,
    showModal: showSaveLangfuseConfigurationModal,
  } = useSetModalState();
  const { setLangfuseConfig, loading } = useSetLangfuseConfig();

  const onSaveLangfuseConfigurationOk = useCallback(
    async (params: ISetLangfuseConfigRequestBody) => {
      const ret = await setLangfuseConfig(params);

      if (ret === 0) {
        hideSaveLangfuseConfigurationModal();
      }
      return ret;
    },
    [hideSaveLangfuseConfigurationModal],
  );

  return {
    loading,
    saveLangfuseConfigurationOk: onSaveLangfuseConfigurationOk,
    saveLangfuseConfigurationVisible,
    hideSaveLangfuseConfigurationModal,
    showSaveLangfuseConfigurationModal,
  };
};

```

## Overview

**Imports** (4 total):
```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useSetLangfuseConfig } from '@/hooks/user-setting-hooks';
import { ISetLangfuseConfigRequestBody } from '@/interfaces/request/system';
import { useCallback } from 'react';
```

**Functions/Constants** (3): useSaveLangfuseConfiguration, onSaveLangfuseConfigurationOk, ret


## Detailed Component Walkthrough

### `useSaveLangfuseConfiguration`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/common-hooks, @/hooks/user-setting-hooks, @/interfaces/request/system, react

**Related Files in `web/src/pages/user-setting/setting-model/langfuse/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-save-langfuse-configuration.tsx`, `use-save-langfuse-configuration_test.tsx`