# File Documentation: button-loading.stories.ts

## File Metadata
- **Path**: `web/src/stories/button-loading.stories.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,727 bytes (1.69 KB)
- **Lines**: 61
- **Words**: 202
- **Characters**: 1,727
- **Last Modified**: 2025-11-19T02:13:24.849589
- **Extension**: `.ts`

## Original Source

```typescript
import type { Meta, StoryObj } from '@storybook/react-webpack5';

import { fn } from 'storybook/test';

import { ButtonLoading } from '@/components/ui/button';

// More on how to set up stories at: https://storybook.js.org/docs/writing-stories#default-export
const meta = {
  title: 'Example/ButtonLoading',
  component: ButtonLoading,
  parameters: {
    // Optional parameter to center the component in the Canvas. More info: https://storybook.js.org/docs/configure/story-layout
    layout: 'centered',
    docs: {
      description: {
        component: `
## Component Description

ButtonLoading is a button component with a loading state and supports displaying loading animation.        `,
      },
    },
  },
  // This component will have an automatically generated Autodocs entry: https://storybook.js.org/docs/writing-docs/autodocs
  tags: ['autodocs'],
  // More on argTypes: https://storybook.js.org/docs/api/argtypes
  argTypes: {
    loading: { control: 'boolean' },
  },
  // Use `fn` to spy on the onClick arg, which will appear in the actions panel once invoked: https://storybook.js.org/docs/essentials/actions#action-args
  args: { onClick: fn() },
} satisfies Meta<typeof ButtonLoading>;

export default meta;
type Story = StoryObj<typeof meta>;

// More on writing stories with args: https://storybook.js.org/docs/writing-stories/args
export const WithLoading: Story = {
  args: {
    loading: true,
    children: 'Button',
  },
  parameters: {
    docs: {
      description: {
        story: `
### Usage Examples

\`\`\`tsx
import { ButtonLoading } from '@/components/ui/button';

<ButtonLoading loading={true}>
  Loading Button
</ButtonLoading>
\`\`\`
        `,
      },
    },
  },
  tags: ['!dev'],
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/stories/button-loading.stories.ts`.

## Structure Analysis

**Exports** (3): meta, meta, WithLoading
**Imports** (4): @storybook/react-webpack5, storybook/test, @/components/ui/button, @/components/ui/button

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/ui/button`
- `@storybook/react-webpack5`
- `storybook/test`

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

- Potential test files: `web/src/stories/button-loading.stories.ts`, `web/src/stories/button-loading.stories.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [button-loading.stories.ts_kw.md](./button-loading.stories.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.356764*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
