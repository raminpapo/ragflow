# File Documentation: ragflow-pagination.stories.ts

## File Metadata
- **Path**: `web/src/stories/ragflow-pagination.stories.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,160 bytes (2.11 KB)
- **Lines**: 69
- **Words**: 246
- **Characters**: 2,160
- **Last Modified**: 2025-11-19T02:13:24.851589
- **Extension**: `.ts`

## Original Source

```typescript
import type { Meta, StoryObj } from '@storybook/react-webpack5';

import { fn } from 'storybook/test';

import { RAGFlowPagination } from '@/components/ui/ragflow-pagination';

// More on how to set up stories at: https://storybook.js.org/docs/writing-stories#default-export
const meta = {
  title: 'Example/RAGFlowPagination',
  component: RAGFlowPagination,
  parameters: {
    // Optional parameter to center the component in the Canvas. More info: https://storybook.js.org/docs/configure/story-layout
    layout: 'centered',
    docs: {
      description: {
        component: `
## Component Description

RAGFlowPagination is a pagination component that helps navigate through large datasets by dividing them into pages. It provides intuitive controls for users to move between pages, adjust page size, and view their current position within the dataset.`,
      },
    },
  },
  // This component will have an automatically generated Autodocs entry: https://storybook.js.org/docs/writing-docs/autodocs
  tags: ['autodocs'],
  // More on argTypes: https://storybook.js.org/docs/api/argtypes
  argTypes: {
    current: { control: 'number' },
    pageSize: { control: 'number' },
    total: { control: 'number' },
  },
  // Use `fn` to spy on the onClick arg, which will appear in the actions panel once invoked: https://storybook.js.org/docs/essentials/actions#action-args
  args: { onChange: fn() },
} satisfies Meta<typeof RAGFlowPagination>;

export default meta;
type Story = StoryObj<typeof meta>;

// More on writing stories with args: https://storybook.js.org/docs/writing-stories/args
export const WithLoading: Story = {
  args: {
    current: 1,
    pageSize: 10,
    total: 100,
    showSizeChanger: true,
  },
  parameters: {
    docs: {
      description: {
        story: `
### Usage Examples

\`\`\`tsx
import { RAGFlowPagination } from '@/components/ui/ragflow-pagination';

  <RAGFlowPagination
    {...pick(pagination, 'current', 'pageSize')}
    total={pagination.total}
    onChange={(page, pageSize) => {
      setPagination({ page, pageSize });
    }}>
  </RAGFlowPagination>
\`\`\`
        `,
      },
    },
  },
  tags: ['!dev'],
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/stories/ragflow-pagination.stories.ts`.

## Structure Analysis

**Exports** (3): meta, meta, WithLoading
**Imports** (4): @storybook/react-webpack5, storybook/test, @/components/ui/ragflow-pagination, @/components/ui/ragflow-pagination

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/ui/ragflow-pagination`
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

- Potential test files: `web/src/stories/ragflow-pagination.stories.ts`, `web/src/stories/ragflow-pagination.stories.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [ragflow-pagination.stories.ts_kw.md](./ragflow-pagination.stories.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.391770*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
