# Documentation: hooks.ts

**Path**: `web/src/pages/user-setting/setting-team/hooks.ts`  
**Lines**: 89  
**Size**: 2302 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useSetModalState, useShowDeleteConfirm } from '@/hooks/common-hooks';
import {
  useAddTenantUser,
  useAgreeTenant,
  useDeleteTenantUser,
  useFetchUserInfo,
} from '@/hooks/user-setting-hooks';
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';

export const useAddUser = () => {
  const { addTenantUser } = useAddTenantUser();
  const {
    visible: addingTenantModalVisible,
    hideModal: hideAddingTenantModal,
    showModal: showAddingTenantModal,
  } = useSetModalState();

  const handleAddUserOk = useCallback(
    async (email: string) => {
      const code = await addTenantUser(email);
      if (code === 0) {
        hideAddingTenantModal();
      }
    },
    [addTenantUser, hideAddingTenantModal],
  );

  return {
    addingTenantModalVisible,
    hideAddingTenantModal,
    showAddingTenantModal,
    handleAddUserOk,
  };
};

export const useHandleDeleteUser = () => {
  const { deleteTenantUser, loading } = useDeleteTenantUser();
  const showDeleteConfirm = useShowDeleteConfirm();
  const { t } = useTranslation();

  const handleDeleteTenantUser = (userId: string) => () => {
    showDeleteConfirm({
      title: t('setting.sureDelete'),
      onOk: async () => {
        const code = await deleteTenantUser({ userId });
        if (code === 0) {
        }
        return;
      },
    });
  };

  return { handleDeleteTenantUser, loading };
};

export const useHandleAgreeTenant = () => {
  const { agreeTenant } = useAgreeTenant();
  const { deleteTenantUser } = useDeleteTenantUser();
  const { data: user } = useFetchUserInfo();

  const handleAgree = (tenantId: string, isAgree: boolean) => () => {
    if (isAgree) {
      agreeTenant(tenantId);
    } else {
      deleteTenantUser({ tenantId, userId: user.id });
    }
  };

  return { handleAgree };
};

export const useHandleQuitUser = () => {
  const { deleteTenantUser, loading } = useDeleteTenantUser();
  const showDeleteConfirm = useShowDeleteConfirm();
  const { t } = useTranslation();

  const handleQuitTenantUser = (userId: string, tenantId: string) => () => {
    showDeleteConfirm({
      title: t('setting.sureQuit'),
      onOk: async () => {
        deleteTenantUser({ userId, tenantId });
      },
    });
  };

  return { handleQuitTenantUser, loading };
};

```

## Overview

**Imports** (4 total):
```typescript
import { useSetModalState, useShowDeleteConfirm } from '@/hooks/common-hooks';
import {
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';
```

**Functions/Constants** (12): useAddUser, handleAddUserOk, code, useHandleDeleteUser, showDeleteConfirm, handleDeleteTenantUser, code, useHandleAgreeTenant, handleAgree, useHandleQuitUser, showDeleteConfirm, handleQuitTenantUser


## Detailed Component Walkthrough

### `useAddUser`
**Type**: Function/Component

### `useHandleDeleteUser`
**Type**: Function/Component

### `handleDeleteTenantUser`
**Type**: Function/Component
**Parameters**: `userId: string`

### `useHandleAgreeTenant`
**Type**: Function/Component

### `handleAgree`
**Type**: Function/Component
**Parameters**: `tenantId: string, isAgree: boolean`

### `useHandleQuitUser`
**Type**: Function/Component

### `handleQuitTenantUser`
**Type**: Function/Component
**Parameters**: `userId: string, tenantId: string`


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/common-hooks, react, react-i18next

**Related Files in `web/src/pages/user-setting/setting-team/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_hooks.ts`, `hooks_test.ts`