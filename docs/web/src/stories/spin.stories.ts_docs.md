# File Documentation: spin.stories.ts

## File Metadata
- **Path**: `web/src/stories/spin.stories.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,488 bytes (2.43 KB)
- **Lines**: 99
- **Words**: 292
- **Characters**: 2,488
- **Last Modified**: 2025-11-19T02:13:24.852589
- **Extension**: `.ts`

## Original Source

```typescript
import type { Meta, StoryObj } from '@storybook/react-webpack5';

import { Spin } from '@/components/ui/spin';

// More on how to set up stories at: https://storybook.js.org/docs/writing-stories#default-export
const meta = {
  title: 'Example/Spin',
  component: Spin,
  parameters: {
    // Optional parameter to center the component in the Canvas. More info: https://storybook.js.org/docs/configure/story-layout
    layout: 'centered',
    docs: {
      description: {
        component: `
## Spin Component

Spin is a loading spinner component that can be used to indicate loading states. It supports different sizes and can wrap other content to create loading overlays.

### Import Path
\`\`\`typescript
import { Spin } from '@/components/ui/spin';
\`\`\`

### Basic Usage
\`\`\`tsx
import { Spin } from '@/components/ui/spin';

function MyComponent() {
  return (
    <Spin spinning={true}>
      <div>Your content here</div>
    </Spin>
  );
}
\`\`\`

### Features
- Three different sizes: small, default, and large
- Can wrap content to create loading overlays
- Smooth animation with CSS transitions
- Customizable styling with className prop
- Built with Tailwind CSS
        `,
      },
    },
  },
  // This component will have an automatically generated Autodocs entry: https://storybook.js.org/docs/writing-docs/autodocs
  tags: ['autodocs'],
  // More on argTypes: https://storybook.js.org/docs/api/argtypes
  argTypes: {
    spinning: {
      description: 'Whether the spinner is active',
      control: { type: 'boolean' },
    },
    size: {
      description: 'Size of the spinner',
      control: { type: 'select' },
      options: ['small', 'default', 'large'],
    },
    className: {
      description: 'Additional CSS classes for styling',
      control: { type: 'text' },
    },
    children: {
      description: 'Content to be wrapped by the spinner',
      control: false,
    },
  },
  // Use `fn` to spy on any callbacks
  args: {},
} satisfies Meta<typeof Spin>;

export default meta;
type Story = StoryObj<typeof meta>;

// More on writing stories with args: https://storybook.js.org/docs/writing-stories/args
export const Default: Story = {
  args: {
    spinning: true,
    size: 'default',
  },
  parameters: {
    docs: {
      description: {
        story: `
### Default Spinner

Shows the basic spinner with default size and active state.

\`\`\`tsx
<Spin spinning={true} size="default" />
\`\`\`
        `,
      },
    },
  },
  tags: ['!dev'],
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/stories/spin.stories.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (3): meta, meta, Default
**Imports** (4): @storybook/react-webpack5, @/components/ui/spin, @/components/ui/spin, @/components/ui/spin

## Detailed Component Breakdown

### Component/Function: `MyComponent`


## Dependencies & Imports

- `@/components/ui/spin`
- `@storybook/react-webpack5`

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

- Potential test files: `web/src/stories/spin.stories.ts`, `web/src/stories/spin.stories.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [spin.stories.ts_kw.md](./spin.stories.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.405025*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
