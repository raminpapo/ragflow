# File Documentation: confirm-delete-dialog.stories.tsx

## File Metadata
- **Path**: `web/src/stories/confirm-delete-dialog.stories.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,369 bytes (2.31 KB)
- **Lines**: 76
- **Words**: 267
- **Characters**: 2,369
- **Last Modified**: 2025-11-19T02:13:24.850589
- **Extension**: `.tsx`

## Original Source

```tsx
import type { Meta, StoryObj } from '@storybook/react-webpack5';

import { fn } from 'storybook/test';

import { ConfirmDeleteDialog } from '@/components/confirm-delete-dialog';
import { Button } from '@/components/ui/button';

// More on how to set up stories at: https://storybook.js.org/docs/writing-stories#default-export
const meta = {
  title: 'Example/ConfirmDeleteDialog',
  component: ConfirmDeleteDialog,
  parameters: {
    // Optional parameter to center the component in the Canvas. More info: https://storybook.js.org/docs/configure/story-layout
    layout: 'centered',
    docs: {
      description: {
        component: `
## Component Description

ConfirmDeleteDialog is a dialog component for confirming delete operations with customizable title and callback functions.        `,
      },
    },
  },
  // This component will have an automatically generated Autodocs entry: https://storybook.js.org/docs/writing-docs/autodocs
  // More on argTypes: https://storybook.js.org/docs/api/argtypes
  argTypes: {
    title: { control: 'text' },
    hidden: { control: 'boolean' },
    onOk: { action: 'onOk' },
    onCancel: { action: 'onCancel' },
  },
  // Use `fn` to spy on the onClick arg, which will appear in the actions panel once invoked: https://storybook.js.org/docs/essentials/actions#action-args
  args: { onOk: fn(), onCancel: fn() },
  tags: ['autodocs'],
} satisfies Meta<typeof ConfirmDeleteDialog>;

export default meta;
type Story = StoryObj<typeof meta>;

// More on writing stories with args: https://storybook.js.org/docs/writing-stories/args
export const Default: Story = {
  args: {
    title: 'Confirm Delete',
    children: <Button variant="destructive">Delete Item</Button>,
  },
  parameters: {
    docs: {
      description: {
        story: `
### Usage Examples

\`\`\`tsx
import { ConfirmDeleteDialog } from '@/components/confirm-delete-dialog';
import { Button } from '@/components/ui/button';

<ConfirmDeleteDialog
  title="Confirm Delete"
  onOk={() => console.log('Confirmed')}
  onCancel={() => console.log('Cancelled')}
>
  <Button variant="destructive">Delete Item</Button>
</ConfirmDeleteDialog>
\`\`\`
        `,
      },
    },
  },
};

export const WithCustomTitle: Story = {
  args: {
    title: 'Are you sure you want to delete this file?',
    children: <Button variant="destructive">Delete File</Button>,
  },
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/stories/confirm-delete-dialog.stories.tsx`.

## Structure Analysis

**Exports** (4): meta, meta, Default, WithCustomTitle
**Imports** (6): @storybook/react-webpack5, storybook/test, @/components/confirm-delete-dialog, @/components/ui/button, @/components/confirm-delete-dialog, @/components/ui/button

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/confirm-delete-dialog`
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

- Potential test files: `web/src/stories/confirm-delete-dialog.stories.tsx`, `web/src/stories/confirm-delete-dialog.stories.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [confirm-delete-dialog.stories.tsx_kw.md](./confirm-delete-dialog.stories.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.367091*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
