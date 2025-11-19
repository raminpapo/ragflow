# File Documentation: index.ts

## File Metadata
- **Path**: `web/src/utils/index.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,092 bytes (1.07 KB)
- **Lines**: 31
- **Words**: 78
- **Characters**: 1,078
- **Last Modified**: 2025-11-19T02:13:24.856589
- **Extension**: `.ts`

## Original Source

```typescript
/**
 * @param  {String}  url
 * @param  {Boolean} isNoCaseSensitive 是否区分大小写
 * @return {Object}
 */
// import numeral from 'numeral';

import { Base64 } from 'js-base64';
import JSEncrypt from 'jsencrypt';

export const getWidth = () => {
  return { width: window.innerWidth };
};
export const rsaPsw = (password: string) => {
  const pub =
    '-----BEGIN PUBLIC KEY-----MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEArq9XTUSeYr2+N1h3Afl/z8Dse/2yD0ZGrKwx+EEEcdsBLca9Ynmx3nIB5obmLlSfmskLpBo0UACBmB5rEjBp2Q2f3AG3Hjd4B+gNCG6BDaawuDlgANIhGnaTLrIqWrrcm4EMzJOnAOI1fgzJRsOOUEfaS318Eq9OVO3apEyCCt0lOQK6PuksduOjVxtltDav+guVAA068NrPYmRNabVKRNLJpL8w4D44sfth5RvZ3q9t+6RTArpEtc5sh5ChzvqPOzKGMXW83C95TxmXqpbK6olN4RevSfVjEAgCydH6HN6OhtOQEcnrU97r9H0iZOWwbw3pVrZiUkuRD1R56Wzs2wIDAQAB-----END PUBLIC KEY-----';
  const encryptor = new JSEncrypt();

  encryptor.setPublicKey(pub);

  return encryptor.encrypt(Base64.encode(password));
};

export default {
  getWidth,
  rsaPsw,
};

export const getFileExtension = (filename: string) =>
  filename.slice(filename.lastIndexOf('.') + 1).toLowerCase();

```

## High-Level Overview

* @param  {String}  url
 * @param  {Boolean} isNoCaseSensitive 是否区分大小写
 * @return {Object}

## Structure Analysis

**Exports** (4): getWidth, rsaPsw, default, getFileExtension
**Imports** (3): numeral, js-base64, jsencrypt

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `js-base64`
- `jsencrypt`
- `numeral`

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

⚠️ **Security**: This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper handling.

## Related Files

- Potential test files: `web/src/utils/index.ts`, `web/src/utils/index.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [index.ts_kw.md](./index.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.459864*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
