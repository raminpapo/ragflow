# File Documentation: skeleton-card.stories.ts

## File Metadata
- **Path**: `web/src/stories/skeleton-card.stories.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,235 bytes (2.18 KB)
- **Lines**: 86
- **Words**: 252
- **Characters**: 2,235
- **Last Modified**: 2025-11-19T02:13:24.852589
- **Extension**: `.ts`

## Original Source

```typescript
import type { Meta, StoryObj } from '@storybook/react-webpack5';

import { SkeletonCard } from '@/components/skeleton-card';

// More on how to set up stories at: https://storybook.js.org/docs/writing-stories#default-export
const meta = {
  title: 'Example/SkeletonCard',
  component: SkeletonCard,
  parameters: {
    // Optional parameter to center the component in the Canvas. More info: https://storybook.js.org/docs/configure/story-layout
    layout: 'centered',
    docs: {
      description: {
        component: `
## SkeletonCard Component

SkeletonCard is a loading placeholder component that displays skeleton lines while content is being loaded. It provides a consistent loading experience with animated placeholders.

### Import Path
\`\`\`typescript
import { SkeletonCard } from '@/components/skeleton-card';
\`\`\`

### Basic Usage
\`\`\`tsx
import { SkeletonCard } from '@/components/skeleton-card';

function MyComponent() {
  return (
    <SkeletonCard className="w-64" />
  );
}
\`\`\`

### Features
- Displays animated skeleton loading placeholders
- Three lines of skeleton content with varying widths
- Customizable styling through className prop
- Consistent spacing and appearance
- Built on top of the Skeleton UI component
        `,
      },
    },
  },
  // This component will have an automatically generated Autodocs entry: https://storybook.js.org/docs/writing-docs/autodocs
  tags: ['autodocs'],
  // More on argTypes: https://storybook.js.org/docs/api/argtypes
  argTypes: {
    className: {
      description: 'Additional CSS classes to apply to the skeleton card',
      control: { type: 'text' },
      type: { name: 'string', required: false },
    },
  },
  args: {
    className: '',
  },
} satisfies Meta<typeof SkeletonCard>;

export default meta;
type Story = StoryObj<typeof meta>;

// More on writing stories with args: https://storybook.js.org/docs/writing-stories/args

export const WithCustomWidth: Story = {
  args: {
    className: 'w-80',
  },
  parameters: {
    docs: {
      description: {
        story: `
### Custom Width

Shows the skeleton card with a custom width applied.

\`\`\`tsx
<SkeletonCard className="w-80" />
\`\`\`
        `,
      },
    },
  },
  tags: ['!dev'],
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/stories/skeleton-card.stories.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (3): meta, meta, WithCustomWidth
**Imports** (4): @storybook/react-webpack5, @/components/skeleton-card, @/components/skeleton-card, @/components/skeleton-card

## Detailed Component Breakdown

### Component/Function: `MyComponent`


## Dependencies & Imports

- `@/components/skeleton-card`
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

- Potential test files: `web/src/stories/skeleton-card.stories.ts`, `web/src/stories/skeleton-card.stories.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [skeleton-card.stories.ts_kw.md](./skeleton-card.stories.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.398481*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
