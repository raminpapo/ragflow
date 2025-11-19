# File Documentation: main.ts

## File Metadata
- **Path**: `web/.storybook/main.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,595 bytes (1.56 KB)
- **Lines**: 64
- **Words**: 106
- **Characters**: 1,595
- **Last Modified**: 2025-11-19T02:13:24.029580
- **Extension**: `.ts`

## Original Source

```typescript
import type { StorybookConfig } from '@storybook/react-webpack5';
import path from 'path';

const config: StorybookConfig = {
  stories: ['../src/**/*.mdx', '../src/**/*.stories.@(js|jsx|mjs|ts|tsx)'],
  staticDirs: ['../public'],
  addons: [
    '@storybook/addon-webpack5-compiler-swc',
    '@storybook/addon-docs',
    '@storybook/addon-onboarding',
    {
      name: '@storybook/addon-styling-webpack',
      options: {
        rules: [
          {
            test: /\.css$/,
            use: [
              'style-loader',
              'css-loader',
              {
                loader: 'postcss-loader',
                options: {
                  postcssOptions: {
                    plugins: [require('tailwindcss'), require('autoprefixer')],
                  },
                },
              },
            ],
          },
          {
            test: /\.less$/,
            use: [
              'style-loader',
              'css-loader',
              {
                loader: 'postcss-loader',
                options: {
                  postcssOptions: {
                    plugins: [require('tailwindcss'), require('autoprefixer')],
                  },
                },
              },
            ],
          },
        ],
      },
    },
  ],
  framework: {
    name: '@storybook/react-webpack5',
    options: {},
  },
  webpackFinal: async (config) => {
    if (config.resolve) {
      config.resolve.alias = {
        ...config.resolve.alias,
        '@': path.resolve(__dirname, '../src'),
      };
    }
    return config;
  },
};
export default config;

```

## High-Level Overview

/*.mdx', '../src/*

## Structure Analysis

**Exports** (1): config
**Imports** (2): @storybook/react-webpack5, path

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@storybook/react-webpack5`
- `path`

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

- Potential test files: `web/.storybook/main.ts`, `web/.storybook/main.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [main.ts_kw.md](./main.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.621644*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
