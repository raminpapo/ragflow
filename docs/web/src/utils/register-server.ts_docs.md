# File Documentation: register-server.ts

## File Metadata
- **Path**: `web/src/utils/register-server.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,247 bytes (2.19 KB)
- **Lines**: 82
- **Words**: 224
- **Characters**: 2,247
- **Last Modified**: 2025-11-19T02:13:24.857589
- **Extension**: `.ts`

## Original Source

```typescript
/* eslint-disable guard-for-in */
import { AxiosRequestConfig, AxiosResponse } from 'axios';
import { isObject } from 'lodash';
import omit from 'lodash/omit';
import { RequestMethod } from 'umi-request';
import request from './next-request';

type Service<T extends string> = Record<
  T,
  (params?: any, urlAppendix?: string) => any
>;

const Methods = ['post', 'delete', 'put'];

const registerServer = <T extends string>(
  opt: Record<T, { url: string; method: string }>,
  request: RequestMethod,
) => {
  const server: Service<T> = {} as Service<T>;
  for (let key in opt) {
    server[key] = (params?: any, urlAppendix?: string) => {
      let url = opt[key].url;
      const requestOptions = opt[key];
      if (urlAppendix) {
        url = url + '/' + urlAppendix;
      }
      if (Methods.some((x) => x === opt[key].method.toLowerCase())) {
        return request(url, {
          method: opt[key].method,
          data: params,
        });
      }

      if (opt[key].method === 'get' || opt[key].method === 'GET') {
        return request.get(url, {
          ...omit(requestOptions, ['method', 'url']),
          params,
        });
      }
    };
  }
  return server;
};

export default registerServer;

export function registerNextServer<T extends string>(
  requestRecord: Record<
    T,
    { url: string | ((...args: Array<any>) => string); method: string }
  >,
) {
  type Server = Record<
    T,
    (
      config?:
        | AxiosRequestConfig<any>
        | Record<string, any>
        | string
        | number
        | boolean
        | undefined,
      useAxiosNativeConfig?: boolean,
    ) => Promise<AxiosResponse<any, any>>
  >;
  const server: Server = {} as Server;

  for (const name in requestRecord) {
    if (Object.prototype.hasOwnProperty.call(requestRecord, name)) {
      const { url, method } = requestRecord[name];
      server[name] = (config, useAxiosNativeConfig = false) => {
        const nextConfig = useAxiosNativeConfig ? config : { data: config };
        const finalConfig = isObject(nextConfig) ? nextConfig : {};
        const nextUrl = typeof url === 'function' ? url(config) : url;
        return request({ url: nextUrl, method, ...finalConfig });
      };
    }
  }

  return server;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/utils/register-server.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): registerServer, registerNextServer
**Imports** (5): axios, lodash, lodash/omit, umi-request, ./next-request

## Detailed Component Breakdown

### Component/Function: `Methods`


## Dependencies & Imports

- `./next-request`
- `axios`
- `lodash/omit`
- `lodash`
- `umi-request`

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

- Potential test files: `web/src/utils/register-server.ts`, `web/src/utils/register-server.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [register-server.ts_kw.md](./register-server.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.473243*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
