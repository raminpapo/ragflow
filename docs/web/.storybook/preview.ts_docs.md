# File Documentation: preview.ts

## File Metadata
- **Path**: `web/.storybook/preview.ts`
- **Type**: TypeScript Source Code
- **Size**: 533 bytes (0.52 KB)
- **Lines**: 24
- **Words**: 51
- **Characters**: 533
- **Last Modified**: 2025-11-19T02:13:24.029580
- **Extension**: `.ts`

## Original Source

```typescript
import '@/locales/config';
import type { Preview } from '@storybook/react-webpack5';
import { createElement } from 'react';
import '../public/iconfont.js';
import { TooltipProvider } from '../src/components/ui/tooltip';

import '../tailwind.css';

const preview: Preview = {
  parameters: {
    controls: {
      matchers: {
        color: /(background|color)$/i,
        date: /Date$/i,
      },
    },
  },
  decorators: [
    (Story) => createElement(TooltipProvider, null, createElement(Story)),
  ],
};

export default preview;

```

## High-Level Overview

This is a TypeScript Source Code located at `web/.storybook/preview.ts`.

## Structure Analysis

**Exports** (1): preview
**Imports** (3): @storybook/react-webpack5, react, ../src/components/ui/tooltip

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../src/components/ui/tooltip`
- `@storybook/react-webpack5`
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

- Potential test files: `web/.storybook/preview.ts`, `web/.storybook/preview.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [preview.ts_kw.md](./preview.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.623363*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
