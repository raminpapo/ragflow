# File Documentation: authorization-util.ts

## File Metadata
- **Path**: `web/src/utils/authorization-util.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,719 bytes (1.68 KB)
- **Lines**: 64
- **Words**: 150
- **Characters**: 1,719
- **Last Modified**: 2025-11-19T02:13:24.853589
- **Extension**: `.ts`

## Original Source

```typescript
import { Authorization, Token, UserInfo } from '@/constants/authorization';
import { getSearchValue } from './common-util';
const KeySet = [Authorization, Token, UserInfo];

const storage = {
  getAuthorization: () => {
    return localStorage.getItem(Authorization);
  },
  getToken: () => {
    return localStorage.getItem(Token);
  },
  getUserInfo: () => {
    return localStorage.getItem(UserInfo);
  },
  getUserInfoObject: () => {
    return JSON.parse(localStorage.getItem('userInfo') || '');
  },
  setAuthorization: (value: string) => {
    localStorage.setItem(Authorization, value);
  },
  setToken: (value: string) => {
    localStorage.setItem(Token, value);
  },
  setUserInfo: (value: string | Record<string, unknown>) => {
    let valueStr = typeof value !== 'string' ? JSON.stringify(value) : value;
    localStorage.setItem(UserInfo, valueStr);
  },
  setItems: (pairs: Record<string, string>) => {
    Object.entries(pairs).forEach(([key, value]) => {
      localStorage.setItem(key, value);
    });
  },
  removeAuthorization: () => {
    localStorage.removeItem(Authorization);
  },
  removeAll: () => {
    KeySet.forEach((x) => {
      localStorage.removeItem(x);
    });
  },
  setLanguage: (lng: string) => {
    localStorage.setItem('lng', lng);
  },
  getLanguage: (): string => {
    return localStorage.getItem('lng') as string;
  },
};

export const getAuthorization = () => {
  const auth = getSearchValue('auth');
  const authorization = auth
    ? 'Bearer ' + auth
    : storage.getAuthorization() || '';

  return authorization;
};

export default storage;

// Will not jump to the login page
export function redirectToLogin() {
  window.location.href = location.origin + `/login`;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/utils/authorization-util.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (3): getAuthorization, storage, redirectToLogin
**Imports** (2): @/constants/authorization, ./common-util

## Detailed Component Breakdown

### Component/Function: `KeySet`


## Dependencies & Imports

- `./common-util`
- `@/constants/authorization`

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

- Potential test files: `web/src/utils/authorization-util.ts`, `web/src/utils/authorization-util.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [authorization-util.ts_kw.md](./authorization-util.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.422372*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
