# File Documentation: auth-hooks.ts

## File Metadata
- **Path**: `web/src/hooks/auth-hooks.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,515 bytes (1.48 KB)
- **Lines**: 55
- **Words**: 114
- **Characters**: 1,515
- **Last Modified**: 2025-11-19T02:13:24.484585
- **Extension**: `.ts`

## Original Source

```typescript
import message from '@/components/ui/message';
import authorizationUtil from '@/utils/authorization-util';
import { useEffect, useMemo, useState } from 'react';
import { useNavigate, useSearchParams } from 'umi';

export const useOAuthCallback = () => {
  const [currentQueryParameters, setSearchParams] = useSearchParams();
  const error = currentQueryParameters.get('error');
  const newQueryParameters: URLSearchParams = useMemo(
    () => new URLSearchParams(currentQueryParameters.toString()),
    [currentQueryParameters],
  );
  const navigate = useNavigate();

  useEffect(() => {
    if (error) {
      message.error(error);
      setTimeout(() => {
        navigate('/login');
        newQueryParameters.delete('error');
        setSearchParams(newQueryParameters);
      }, 1000);
      return;
    }

    const auth = currentQueryParameters.get('auth');
    if (auth) {
      authorizationUtil.setAuthorization(auth);
      newQueryParameters.delete('auth');
      setSearchParams(newQueryParameters);
      navigate('/');
    }
  }, [
    error,
    currentQueryParameters,
    newQueryParameters,
    navigate,
    setSearchParams,
  ]);

  console.debug(currentQueryParameters.get('auth'));
  return currentQueryParameters.get('auth');
};

export const useAuth = () => {
  const auth = useOAuthCallback();
  const [isLogin, setIsLogin] = useState<Nullable<boolean>>(null);

  useEffect(() => {
    setIsLogin(!!authorizationUtil.getAuthorization() || !!auth);
  }, [auth]);

  return { isLogin };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/hooks/auth-hooks.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): useOAuthCallback, useAuth
**Imports** (4): @/components/ui/message, @/utils/authorization-util, react, umi

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/ui/message`
- `@/utils/authorization-util`
- `react`
- `umi`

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

- Potential test files: `web/src/hooks/auth-hooks.ts`, `web/src/hooks/auth-hooks.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [auth-hooks.ts_kw.md](./auth-hooks.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.796084*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
