# File Documentation: jest.config.ts

## File Metadata
- **Path**: `web/jest.config.ts`
- **Type**: TypeScript Source Code
- **Size**: 979 bytes (0.96 KB)
- **Lines**: 34
- **Words**: 92
- **Characters**: 979
- **Last Modified**: 2025-11-19T02:13:24.031579
- **Extension**: `.ts`

## Original Source

```typescript
import { Config, configUmiAlias, createConfig } from 'umi/test';

export default async () => {
  return (await configUmiAlias({
    ...createConfig({
      target: 'browser',
      jsTransformer: 'esbuild',
      // config opts for esbuild , it will pass to esbuild directly
      jsTransformerOpts: { jsx: 'automatic' },
    }),
    setupFilesAfterEnv: ['<rootDir>/jest-setup.ts'],
    collectCoverageFrom: [
      '**/*.{ts,tsx,js,jsx}',
      '!.umi/**',
      '!.umi-test/**',
      '!.umi-production/**',
      '!.umirc.{js,ts}',
      '!.umirc.*.{js,ts}',
      '!jest.config.{js,ts}',
      '!coverage/**',
      '!dist/**',
      '!config/**',
      '!mock/**',
    ],
    // if you require some es-module npm package, please uncomment below line and insert your package name
    // transformIgnorePatterns: ['node_modules/(?!.*(lodash-es|your-es-pkg-name)/)']
    coverageThreshold: {
      global: {
        lines: 1,
      },
    },
  })) as Config.InitialOptions;
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/jest.config.ts`.

## Structure Analysis

**Exports** (1): async
**Imports** (1): umi/test

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `umi/test`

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

- Potential test files: `web/jest.config.ts`, `web/jest.config.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [jest.config.ts_kw.md](./jest.config.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.632511*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
